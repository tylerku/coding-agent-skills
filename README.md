# Coding Agent Skills

A versioned collection of individually installable coding-agent skills.

The workflow definitions follow the shared Agent Skills `SKILL.md` format and include host adapters for Codex and Claude Code. Host-specific interface metadata is optional and never changes the underlying review or test contract.

## Available skills

| Skill | Description | Current release |
| --- | --- | --- |
| `pr-review` | Focused single-reviewer must-fix gate for open pull requests | `pr-review-v1.2.2` |
| `super-review` | Comprehensive, provider-neutral review and repair of GitHub pull requests | `super-review-v2.0.1` |
| `plan-super-review` | Independent, read-only principal-engineer review of a design doc or implementation plan before implementation | `plan-super-review-v1.0.0` |
| `smoke-test` | Risk-scaled runtime feature challenges with edge cases and screenshot evidence | `smoke-test-v1.3.0` |
| [`pair-programming`](skills/pair-programming/) | Use `staff-engineer` with one read-only partner throughout design, implementation and testing | `main` (untagged) |
| [`staff-engineer`](skills/staff-engineer/) | Design, implement, test, and simplify a change in one session using SOLID principles | `main` (untagged) |
| `pr-tracker` | One progress page, with a tab per project, for features built over several pull requests | `pr-tracker-v1.0.0` |

## Install one skill in Codex

Ask Codex:

> Use `$skill-installer` to install `super-review` from `https://github.com/tylerku/coding-agent-skills/tree/super-review-v2.0.1/skills/super-review`.

Or install the focused gate:

> Use `$skill-installer` to install `pr-review` from `https://github.com/tylerku/coding-agent-skills/tree/pr-review-v1.2.2/skills/pr-review`.

Or install the pre-implementation plan reviewer:

> Use `$skill-installer` to install `plan-super-review` from `https://github.com/tylerku/coding-agent-skills/tree/plan-super-review-v1.0.0/skills/plan-super-review`.

Or install the runtime journey tester:

> Use `$skill-installer` to install `smoke-test` from `https://github.com/tylerku/coding-agent-skills/tree/smoke-test-v1.3.0/skills/smoke-test`.

The repository is public, so the installer can download a skill without GitHub repository access. The skill becomes available on the next Codex turn after installation.

## Install one skill in Claude Code

Claude Code discovers personal skills under `~/.claude/skills/` and invokes them with slash commands. Check out the release you want, then use the repository installer so only the selected skill is copied:

```bash
git clone --depth 1 --branch super-review-v2.0.1 https://github.com/tylerku/coding-agent-skills.git
cd coding-agent-skills
python3 scripts/install_skill.py super-review --host claude
```

Replace the tag and skill name with `pr-review-v1.2.2` / `pr-review`, `plan-super-review-v1.0.0` / `plan-super-review`, `pr-tracker-v1.0.0` / `pr-tracker`, or `smoke-test-v1.3.0` / `smoke-test` as needed. The installer refuses to overwrite an existing skill or bundled Claude agent definition. Before upgrading, preserve or remove the old skill directory and any associated definitions under `~/.claude/agents/coding-agent-skills/`. Claude Code detects additions inside existing personal skills and agents directories live. Restart Claude Code when either top-level directory did not exist when the session started.

The same installer can install a checked-out release into Codex with `--host codex`, or both personal skill directories with `--host both`. When a skill bundles Claude Code subagents, the installer places those definitions under `~/.claude/agents/coding-agent-skills/` and refuses to overwrite an existing definition.

For a project-scoped Claude Code installation, copy into that repository's `.claude/skills/` directory instead:

```bash
python3 scripts/install_skill.py super-review --host claude --skills-directory /path/to/project/.claude/skills
```

Each skill lives in `skills/<skill-name>/`. Install the skills you want, including any companion named below. Neither installer overwrites an existing destination skill directory. Before upgrading, preserve or remove the existing installation deliberately, then install the desired release tag.

## Use pair-programming

Pair Programming loads the installed Staff Engineer instructions for every task. For a fresh installation, run both commands from the same checkout of `main`. Use `--host claude` or `--host codex` for a single host.

```bash
python3 scripts/install_skill.py staff-engineer --host both
python3 scripts/install_skill.py pair-programming --host both
```

If either skill is already installed, preserve local edits and update that copy from the same checkout. An older Staff Engineer that prohibits all delegation needs updating before pairing.

In Claude Code, try `/pair-programming Fix duplicate notifications after a job retry and add a regression test.` In Codex, use `$pair-programming` with the same request.

The writer owns all edits. One read-only partner forms an independent view, investigates risks while the writer codes, checks meaningful milestones and challenges the tests and final diff. The host must allow delegation. Any required fresh review stays separate.

## Use staff-engineer

Staff Engineer works solo by default. It uses the delegation rules of an explicitly requested collaborative workflow when the host permits it.

From a checkout of `main`, run `python3 scripts/install_skill.py staff-engineer --host claude`. Use `--host both` to install it for Codex too.

In Claude Code, try `/staff-engineer Fix duplicate notifications when a job retries and add a regression test.` In Codex, use `$staff-engineer` with the same request.

## Use super-review

From an existing pull request or a clean, committed feature branch, ask:

> Run `$super-review` on PR #123.

In Claude Code, invoke the same workflow with:

> `/super-review PR #123`

Economy is the default. It uses up to five reviewer agents, and related angles share one. Every reviewer agent looks at the whole PR, and one of them only judges whether the overall approach is right. A verifier then checks whether each reported problem is real, and a judge decides which ones are worth fixing, how to fix them, and which have to be fixed before the PR merges. Ask for `using the Balanced profile` to give each angle its own agent, or `using the Maximum profile` for stronger models or more effort on most of them.

The skill reviews one open pull request. If the branch doesn't have one, it can push the committed changes and open a draft. The session that built the code makes the fixes. If there isn't one, the skill makes them itself. After each round, a new agent checks the fixes. Only the first round reviews the whole PR, and another round runs only for problems that have to be fixed before the PR merges, up to three rounds in all. One comment on the PR says what was fixed, what was left alone and why, and what the owner has to decide. The skill never merges, deploys, approves, force-pushes, or commits unfinished work. Ask for a report only if you don't want any code changed, and say so if you don't want a PR created.

## Use pr-review

Run the focused gate in a cold independent task. In Codex:

> Run `$pr-review` on PR #123.

In Claude Code:

> `/pr-review PR #123`

## Use plan-super-review

Run the plan review in a cold task that did not author the plan, naming the runner and model you want. In Codex:

> Run `$plan-super-review` on `docs/plans/feature.md` against `dev`.

In Claude Code:

> `/plan-super-review docs/plans/feature.md against dev`

The review is read-only. It verifies every claim in the plan against the code at the frozen base SHA, treats its nine dimensions as a non-exhaustive floor rather than a closed checklist, applies the shared observability and failure-visibility standard, and returns `APPROVE`, `CHANGES_REQUIRED`, `BLOCKED`, or `STALE` with `blocker`, `warning`, and `improvement` findings. The caller selects the runner and model; without one, it resolves the frontier tier in `reviewer-models.yml`.

## Use smoke-test

Ask:

> Run `$smoke-test` on the affected critical journeys, capture every meaningful checkpoint on desktop and mobile, and publish the evidence to the matching PR if one exists.

In Claude Code, invoke the same workflow with:

> `/smoke-test Test the affected critical journeys, capture every meaningful checkpoint on desktop and mobile, and publish the evidence to the matching PR if one exists.`

The skill does not require a pull request. It runs against the application, reports screenshot-backed observations in the session, and publishes a canonical informational PR comment only when the tested checkout is clean and exactly matches the PR head.

## Use pr-tracker

The skill is meant to start on its own once a plan comes to two or more PRs. You can also ask:

> `/pr-tracker` Add this feature to the PR tracker.

There is one tracker page for all your projects, with a tab for each. For each project it shows every PR by feature, which one is in progress, whether each was super reviewed and smoke tested, and what needs you. Expand a PR to see what it does and how it's built. Sessions update the page as they work, and a feature is removed once its PRs are merged, reviewed and tested and its release steps are done. Every tracker uses the same template, and the build script rejects text that runs too long.

## Project-specific rules

Keep reusable review principles in the global skill. Each project may extend them with:

- `docs/code-review/review-policy.yml`
- `docs/code-review/reviewers.yml`
- linked rubric files under `docs/code-review/`

Project review definitions extend the global rubrics by default. Replacement must be explicit.

Projects may optionally define smoke-test journeys and runtime instructions under `docs/smoke-test/`. Smoke-test project definitions also extend the global defaults unless replacement is explicit.

## Repository structure

```text
skills/
├── pair-programming/
├── plan-super-review/
├── pr-review/
├── pr-tracker/
├── smoke-test/
├── staff-engineer/
└── super-review/
```

Keep local links and bundled resources inside each skill directory. When composing workflows, load installed companion skills by name and document the dependency. Add future skills as sibling directories under `skills/`.

## Development

Run the repository validator before opening a pull request:

```bash
python3 -m pip install pyyaml
python3 scripts/validate_skills.py
```

Publish stable revisions with skill-specific tags such as `super-review-v1.0.0` so teammates can install a pinned version without coupling every skill's release cadence.
