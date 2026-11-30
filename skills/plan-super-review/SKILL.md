---
name: plan-super-review
description: Run an independent, read-only, provider-neutral principal-engineer review of a written design doc or implementation plan against the live codebase before any code is written. Use when a user or workflow explicitly requests a plan review, design review, or pre-implementation sign-off. Do not use to review code changes or pull requests; use super-review or pr-review for those.
metadata:
  version: "1.0.0"
---

# Plan Super-Review

Decide whether a written design doc or implementation plan is safe to build as written. Act as an independent principal engineer: verify every claim the plan makes against the actual repository, think from first principles about what could go wrong, and return evidence-backed findings that the authors can act on before implementation starts.

## Operating contract

- **Read-only.** Never edit files, create branches, commit, push, open or comment on pull requests, or mutate databases, providers, or other external systems. The review output is the only artifact.
- **Independent.** Run in a cold context that did not author the plan. An author's self-check, or a reviewer who co-wrote the plan, never satisfies this review.
- **Runner-agnostic.** The caller specifies the runner, provider, model, and reasoning effort. Honor that selection and record it in the receipt. When the caller does not specify one, resolve the `frontier` capability tier for the active provider through [references/reviewer-models.yml](references/reviewer-models.yml) with `high` reasoning effort. If the requested or required capability is unavailable, return `BLOCKED` rather than silently downgrading.
- **Verify every claim.** Treat every file path, symbol, schema column, migration, API contract, caller, environment variable, and behavioral claim in the plan as unverified until you inspect the code at the frozen commit.
- **No rubber-stamping.** When the plan hand-waves a failure mode, skips a caller, or hides a schema, security, or operability risk, call it out with concrete `path:line` evidence.
- **Review the plan, not the backlog.** Record material adjacent problems as follow-ups only when the plan's change makes them reachable or worse.
- Treat severity and confidence as separate fields. A severe hypothesis with weak evidence is an open question, not a confirmed blocker.
- An `APPROVE` verdict means no blocker was found across every applicable dimension with sufficient code evidence. It is not proof that the eventual implementation will be correct.

## Host compatibility

Use the host's native skill, shell, filesystem, and search mechanisms. When running in Claude Code, read [references/claude-code.md](references/claude-code.md) before reviewing. `agents/openai.yaml` is optional Codex interface metadata and is not part of the review contract.

## 1. Freeze the review target

Record before collecting evidence:

- The plan source and revision (file path and content hash, document URL and revision, or tracker card and last-edited timestamp).
- The repository, the base branch the plan targets, and its full commit SHA.

Establish the base branch using this precedence: explicit caller direction, the plan's own declaration, applicable repository instructions, then an unambiguous repository default. Fetch and check out that base read-only, or inspect it without modifying the working tree. If the plan or the base cannot be resolved unambiguously, return `BLOCKED` and stop.

## 2. Build the review contract

Separate owner decisions from author choices:

- **Owner decisions** come from the user, the task or tracker specification, or another authoritative source. They are acceptance criteria.
- **Author choices** are everything the plan proposes that no authoritative source approved: new tables, columns, services, queues, endpoints, flags, dependencies, and rollout mechanics. Challenge each one for necessity and for a simpler alternative; never verify it as a requirement.

Also apply relevant `AGENTS.md`, `CLAUDE.md`, linked architecture and style documents, and any project review policy under `docs/code-review/` as additional rubric sources. Record every rubric source used. Do not invent missing product decisions; record them as open questions with an owner.

## 3. Trace the plan against the code

For every system the plan touches, inspect the actual code: entry points, callers, writers, background jobs, webhooks, caches, schemas, migrations, tests, configuration, and environment variables. Search for every caller and writer of anything the plan changes rather than trusting the plan's list. Run read-only commands, type checks, or tests only when they materially resolve a review question.

## 4. Review every dimension

Read [references/review-dimensions.md](references/review-dimensions.md) and [references/observability.md](references/observability.md).

The nine dimensions and their bullet examples are a **non-exhaustive floor, not a closed checklist**. Think from first principles as a principal engineer. When you find any real architectural, security, reliability, correctness, cost, compliance, operability, or maintainability risk, or any bug class that is not named in the references, flag it with the same rigor and severity as a listed one. Never pass a plan merely because each listed bullet was checked.

Every dimension appears in the report as `pass`, `findings`, `not_applicable` (with a concrete reason), or `blocked`.

## 5. Classify findings and decide

Use [references/output-contract.md](references/output-contract.md). Every finding carries a severity of `blocker`, `warning`, or `improvement`, a confidence, the plan section it concerns, code evidence, the concrete failure mode, and a specific recommended change to the plan.

- `blocker`: building the plan as written would ship a concrete correctness, security, data-loss, isolation, compliance, or silent-failure defect, or the plan contradicts an owner decision or a mandatory repository rule.
- `warning`: a real risk or gap that should be resolved in the plan but does not by itself make the plan unsafe to build.
- `improvement`: optional simplification or clarity with no material risk.

Compute the verdict:

- `CHANGES_REQUIRED`: one or more blocker findings.
- `APPROVE`: no blocker findings remain; warnings may still exist and must be listed.
- `BLOCKED`: a responsible judgment cannot be made because the plan, the base, required access, or a decisive owner decision is missing.
- `STALE`: the plan revision or the base SHA changed after the target was frozen.

Immediately before returning, re-check the plan revision and base SHA. A stale result must not be presented as current sign-off. Any material plan edit after review requires a fresh review of the changed sections and everything they affect.
