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
| `pr-tracker` | One progress page, with a tab per project, for features built over several pull requests | `pr-tracker-v1.0.0` |

## Feature delivery

Use `$feature-delivery` with a feature request or one task link. “Plan a way to undo archiving” returns a short plan without creating a task or starting a build. “Start delivery of undo archive” initiates [full delivery](skills/feature-delivery/SKILL.md#capture-a-manual-kickoff). The coordinator reuses a matching Notion card or, when authorized, creates one with a short title and puts details in the body.

During full delivery the coordinator [updates the task status](skills/feature-delivery/SKILL.md#track-delivery-in-notion) automatically. Backlog moves to Planning, In Development, In Review, Awaiting Approval and finally Done after a verified merge. Needs Attention indicates a blocker that requires the owner. Archived stays manual. Changing a card's status never starts delivery.

Product and Engineering can [refine the feature](skills/feature-delivery/SKILL.md#define-scope-and-success) when an addition directly improves the requested outcome, customers would reasonably expect it and the combined changes add no significant complexity, cost or risk. Log meaningful additions for independent review. Keep other worthwhile ideas for sprint planning.

For new screens and meaningful UI changes, the UX/UI Designer [operates Claude Design](skills/feature-delivery/references/claude-design.md) in an authorized signed-in browser, verifies the saved prototype and handles revisions. The coordinator routes verified work to Product for approval before engineering handoff. With permission it adds the approved design link to the private task. Planning alone makes no design edits.

Before implementation, one fresh Principal Engineer [reviews the plan](skills/feature-delivery/SKILL.md#plan-review-depth). A local, low-risk change gets a focused review. Complex, uncertain or consequential plans use the full `plan-super-review` skill. Install it alongside the coordinator with `python3 scripts/install_skill.py plan-super-review --host codex`. Direct requests for `plan-super-review` always use its full contract.

After required approvals, the coordinator automatically [spawns one Staff Engineer](skills/feature-delivery/SKILL.md#staff-engineer-through-merge) to implement and test the feature on a branch and open the PR. The same engineer handles fixes through merge, resuming between reviews. Routine choices stay with the engineer. Material technical changes go to Engineering, customer experience changes to Product, and mixed changes to both before implementation.

[QA](skills/feature-delivery/SKILL.md#qa-and-smoke-testing) defines scenarios before implementation, then runs `smoke-test` on the reviewed PR commit. The Staff Engineer owns fixes and decides when to add regression tests. QA independently retests the updated candidate and passes the evidence to Product.

The [VP of Product](skills/feature-delivery/SKILL.md#final-product-review) checks the customer outcome and experience against QA evidence, decides when to try the feature firsthand and passes the accepted candidate to the independent decision audit.

The coordinator [consults Legal as needed](skills/feature-delivery/SKILL.md#legal-risk-check) when a feature changes outreach, permissions, data use or customer promises in a legally significant way. A substantiated legal risk holds affected delivery while Product and Engineering resolve it. A required review that is still pending also prevents a merge recommendation.

After Product acceptance, a fresh auditor inspects the implementation before reading the decision log. The [pilot walkthrough](skills/feature-delivery/references/decision-audit.md#walkthrough-and-outcome) covers every consequential choice, including those the auditor supports and concerns already resolved. The coordinator waits for explicit owner acceptance of the audit before recommending merge. Final merge approval remains separate.

The coordinator presents the reviewed PR, target branch, evidence and risks. Once the owner [approves that merge](skills/feature-delivery/SKILL.md#final-merge-approval), the coordinator rechecks the candidate, merges it through the repository's normal protections and verifies the result. A new PR head or target branch needs fresh approval.

Install with `python3 scripts/install_skill.py feature-delivery --host codex`. Install the company skills below for memory and specialist consultation. Without them the coordinator can still draft a provisional plan from supplied context.

## Company advisors

Use `company-council` for “Run this feature by the team” and `company-memory` for retrieval and authorized writes. Each specialist can work independently. Available roles are `advisor-ux`, `advisor-engineering`, `advisor-legal`, `advisor-marketing`, `advisor-product`, `advisor-security`, `advisor-success`, `advisor-finance`, `advisor-strategy` and `advisor-qa`.

Install from this checkout with `python3 scripts/install_skill.py company-council --host codex`. Repeat for desired skills. Use `--host claude` for Claude Code. Other hosts can read the Markdown directly. Connect each host separately to the intended private Notion workspace.

Supply the hub link privately or use “Company Agent Memory” or “{company} — Company Memory”. Keep a Company Brief and Decision Log under the hub. Add Advisor Memory for shared and role-specific notes. See the [memory workflow](skills/company-memory/SKILL.md) for fields and record handling. Views organize the same underlying records. Keep sensitive data out.

Reviews are read-only. One coordinator handles authorized saves. Explicitly authorize automatic capture for the intended company and categories if desired. Advisors preserve bounded autonomy by identifying the outcome and constraints and leaving equivalent implementation choices open.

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

Each skill lives in a self-contained `skills/<skill-name>/` directory, so teammates can install only the skill they want. Neither installer overwrites an existing destination skill directory. Before upgrading, preserve or remove the existing installation deliberately, then install the desired release tag.

## Use super-review

From an existing pull request or a clean, committed feature branch, ask:

> Run `$super-review` on PR #123.

In Claude Code, invoke the same workflow with:

> `/super-review PR #123`

On this branch, [feature delivery](skills/feature-delivery/SKILL.md#code-review-depth) hands ready PRs to `super-review`. Install both skills from the same revision for automatic selection. The pinned v2.0.1 release defaults to Economy.

By default, [review depth](skills/super-review/references/model-routing.md) follows the actual PR. Economy groups related angles for simple changes. Balanced gives each applicable angle a reviewer for complex or uncertain changes. Maximum adds stronger models or more effort for high-consequence changes. You can request a profile by name. Every profile retains an independent Principal Engineer, a verifier to check findings and a judge to decide which fixes matter.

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
├── plan-super-review/
├── pr-review/
├── pr-tracker/
├── smoke-test/
└── super-review/
```

Every skill must remain self-contained: its local links and required resources cannot escape its own directory. Add future skills as sibling directories under `skills/`.

## Development

Run the repository validator before opening a pull request:

```bash
python3 -m pip install pyyaml
python3 scripts/validate_skills.py
```

Publish stable revisions with skill-specific tags such as `super-review-v1.0.0` so teammates can install a pinned version without coupling every skill's release cadence.
