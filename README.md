# Coding Agent Skills

A versioned collection of individually installable coding-agent skills.

The workflow definitions follow the shared Agent Skills `SKILL.md` format and include host adapters for Codex and Claude Code. Host-specific interface metadata is optional and never changes the underlying review or test contract.

## Available skills

| Skill | Description | Current release |
| --- | --- | --- |
| `pr-review` | Focused single-reviewer must-fix gate for open pull requests | `pr-review-v1.2.2` |
| `super-review` | Comprehensive, provider-neutral review and repair of GitHub pull requests | `super-review-v1.12.0` |
| `plan-super-review` | Independent, read-only principal-engineer review of a design doc or implementation plan before implementation | `plan-super-review-v1.0.0` |
| `smoke-test` | Risk-scaled runtime feature challenges with edge cases and screenshot evidence | `smoke-test-v1.3.0` |

## Install one skill in Codex

Ask Codex:

> Use `$skill-installer` to install `super-review` from `https://github.com/tylerku/coding-agent-skills/tree/super-review-v1.12.0/skills/super-review`.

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
git clone --depth 1 --branch super-review-v1.12.0 https://github.com/tylerku/coding-agent-skills.git
cd coding-agent-skills
python3 scripts/install_skill.py super-review --host claude
```

Replace the tag and skill name with `pr-review-v1.2.2` / `pr-review`, `plan-super-review-v1.0.0` / `plan-super-review`, or `smoke-test-v1.3.0` / `smoke-test` as needed. The installer refuses to overwrite an existing skill or bundled Claude agent definition. Before upgrading, preserve or remove the old skill directory and any associated definitions under `~/.claude/agents/coding-agent-skills/`. Claude Code detects additions inside existing personal skills and agents directories live. Restart Claude Code when either top-level directory did not exist when the session started.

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

Economy is the default: it groups related review angles into normally at most four dimension reviewers while retaining Balanced model capability and reasoning requirements. Each group uses the strongest requirements among its applicable roles. History and mechanical checks share those groups, every dimension still gets its own result, and a separate adjudicator runs only when material findings require validation. Explicit role-specific model or independence constraints may require extra invocations. Every profile also runs a principal-engineer reviewer in its own invocation. It judges whether the overall approach is what an expert who knows the codebase would have built, and returns a verdict with ranked recommendations. Material recommendations go through adjudication like any other finding; the rest are advice. When two or more findings are accepted, or a finding lands in code an earlier fix already touched, a separate root-cause reviewer groups them by the design problem that produced them, and repair fixes that design problem instead of patching each finding. The architecture reviewer also searches the whole repository for other code that performs the same operation as the change (a second way to check a refund's status, another payout path with its own hold check) and reports an inventory of every copy it finds. Request `using the Balanced profile` for separate dimension specialists, or `using the Maximum profile` for the strongest configured review requirements.

The skill requires exactly one matching open GitHub pull request before specialist review. When none exists, an explicit run may normally push an already committed, clean, unambiguous feature branch and create one draft PR; unsafe or ambiguous setups stop without mutation. It then repairs clear accepted blockers and warnings in up to three bounded rounds: each round pushes one repair commit to the unchanged PR head and is verified by fresh reviewers, and a further round runs only for new fixable findings that verification uncovers. It reports fixed versus unresolved findings and which round fixed each. It never creates a branch or non-draft PR, commits dirty work, force-pushes, approves, requests changes, deploys, or merges. Ask for `report-only` behavior when no review-triggered source changes are wanted, and explicitly opt out when no PR should be created.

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
