#!/usr/bin/env python3
"""Build a PR tracker page from its content, or get the content back out of a page.

    build.py tracker.json tracker.html            check the content and write the page
    build.py --extract tracker.html tracker.json  save a page's content to edit
"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "template.html"
DATA = re.compile(r'<script type="application/json" id="tracker-data">(.*?)</script>', re.DOTALL)
STATUSES = ("planned", "building", "review", "merged")
CHECK_STATES = ("none", "running", "done", "stale", "skipped")

# Most words allowed in each field, so the page stays quick to read.
WORDS = {"project": 5, "goal": 25, "now": 35, "name": 5, "title": 9, "summary": 18, "needsYou": 25}
BULLET_WORDS = 22
BULLETS = 5

TOP = {"projects", "updated"}
PROJECT = {"name", "goal", "now", "needsYou", "features"}
FEATURE = {"name", "prs", "release", "later"}
PR = {"title", "summary", "status", "url", "needsYou", "does", "how", "checks", "superReview", "smokeTest"}
SETTLED = ("done", "skipped")


def check(data: dict) -> list[str]:
    errors: list[str] = []

    def text(value: object, where: str, limit: int) -> None:
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{where}: needs text")
        elif len(value.split()) > limit:
            errors.append(f"{where}: {len(value.split())} words, limit is {limit}")

    def bullets(value: object, where: str, most: int | None = BULLETS) -> None:
        if not isinstance(value, list):
            errors.append(f"{where}: must be a list")
            return
        if most and len(value) > most:
            errors.append(f"{where}: {len(value)} bullets, limit is {most}")
        for i, item in enumerate(value, 1):
            text(item, f"{where}[{i}]", BULLET_WORDS)

    def unknown(value: object, allowed: set[str], where: str) -> bool:
        if not isinstance(value, dict):
            errors.append(f"{where}: must be an object")
            return False
        for key in sorted(set(value) - allowed):
            errors.append(f"{where}: unknown field {key!r}")
        return True

    unknown(data, TOP, "tracker")
    projects = data.get("projects")
    if not isinstance(projects, list):
        return errors + ["projects: must be a list"]
    names = [p.get("name") for p in projects if isinstance(p, dict)]
    for name in {n for n in names if names.count(n) > 1}:
        errors.append(f"project {name!r}: listed twice")
    for p, project in enumerate(projects, 1):
        if not unknown(project, PROJECT, f"project {p}"):
            continue
        pw = f"project {project.get('name') or p}"
        text(project.get("name"), f"{pw} name", WORDS["project"])
        text(project.get("now"), f"{pw} now", WORDS["now"])
        if "goal" in project:
            text(project["goal"], f"{pw} goal", WORDS["goal"])
        asks = project.get("needsYou", [])
        if not isinstance(asks, list):
            errors.append(f"{pw} needsYou: must be a list")
        else:
            for ask in asks:
                text(ask, f"{pw} needsYou", WORDS["needsYou"])
        features = project.get("features")
        if not isinstance(features, list) or not features:
            errors.append(f"{pw}: needs at least one feature")
            continue
        number = 0
        for f, feature in enumerate(features, 1):
            if not unknown(feature, FEATURE, f"{pw} feature {f}"):
                continue
            fw = f"{pw} feature {feature.get('name') or f}"
            text(feature.get("name"), f"{pw} feature {f} name", WORDS["name"])
            bullets(feature.get("later", []), f"{fw} later", None)
            for i, step in enumerate(feature.get("release", []), 1):
                if not isinstance(step, dict) or not isinstance(step.get("done"), bool):
                    errors.append(f'{fw} release[{i}]: must be {{"text": ..., "done": true or false}}')
                else:
                    text(step.get("text"), f"{fw} release[{i}]", BULLET_WORDS)
            if not feature.get("prs"):
                errors.append(f"{fw}: needs at least one PR")
            for pr in feature.get("prs") or []:
                number += 1
                where = f"{pw} PR {number}"
                if not unknown(pr, PR, where):
                    continue
                text(pr.get("title"), f"{where} title", WORDS["title"])
                text(pr.get("summary"), f"{where} summary", WORDS["summary"])
                status = pr.get("status")
                if status not in STATUSES:
                    errors.append(f"{where} status: must be one of {', '.join(STATUSES)}")
                for key in ("superReview", "smokeTest"):
                    if status != "planned" and pr.get(key) not in CHECK_STATES:
                        errors.append(f"{where} {key}: must be one of {', '.join(CHECK_STATES)}")
                url = pr.get("url")
                if url and not str(url).startswith("https://"):
                    errors.append(f"{where} url: must start with https://")
                if status in ("review", "merged") and not url:
                    errors.append(f"{where} url: needed once the PR is in review or merged")
                asks = pr.get("needsYou") or []
                for ask in asks if isinstance(asks, list) else [asks]:
                    text(ask, f"{where} needsYou", WORDS["needsYou"])
                for key in ("does", "how"):
                    bullets(pr.get(key), f"{where} {key}")
                    if pr.get(key) == []:
                        errors.append(f"{where} {key}: needs at least one bullet")
                bullets(pr.get("checks", []), f"{where} checks")
    return errors


def finished(feature: dict) -> bool:
    """Every PR merged with its review and test settled, and every step after the PRs done."""
    prs_done = all(
        pr["status"] == "merged" and pr.get("superReview") in SETTLED and pr.get("smokeTest") in SETTLED
        for pr in feature["prs"]
    )
    return prs_done and all(step["done"] for step in feature.get("release", []))


def prune(data: dict) -> list[str]:
    """Remove finished features, then projects with nothing left. Returns what was removed."""
    removed = []
    for project in data["projects"]:
        for feature in [f for f in project["features"] if finished(f)]:
            project["features"].remove(feature)
            removed.append(f"feature {feature['name']!r} in {project['name']}")
    for project in [p for p in data["projects"] if not p["features"]]:
        data["projects"].remove(project)
        removed.append(f"project {project['name']} (nothing left in progress)")
    return removed


def main() -> None:
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == "--extract":
        match = DATA.search(Path(args[1]).read_text(encoding="utf-8"))
        if not match:
            raise SystemExit("This page was not made by pr-tracker: it has no tracker data.")
        content = json.dumps(json.loads(match.group(1)), indent=2, ensure_ascii=False)
        Path(args[2]).write_text(content + "\n", encoding="utf-8")
        print(f"Saved the content to {args[2]}")
        return
    if len(args) != 2:
        raise SystemExit(__doc__)

    data = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    errors = check(data)
    if errors:
        raise SystemExit("Not built. Fix these:\n" + "\n".join(f"- {e}" for e in errors))

    for item in prune(data):
        print(f"Removed finished {item}")
    data["updated"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    # "<" is escaped so no text can close the script tag early.
    blob = json.dumps(data, indent=1, ensure_ascii=False).replace("<", "\\u003c")
    page = TEMPLATE.read_text(encoding="utf-8")
    page = page.replace("__TITLE__", "PR Tracker").replace("__DATA__", blob)
    Path(args[1]).write_text(page, encoding="utf-8")
    for project in data["projects"]:
        prs = [pr for feature in project["features"] for pr in feature["prs"]]
        merged = sum(pr["status"] == "merged" for pr in prs)
        print(f"{project['name']}: {merged} of {len(prs)} merged")
    print(f"Built {args[1]}")

if __name__ == "__main__":
    main()
