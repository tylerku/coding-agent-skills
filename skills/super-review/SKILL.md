---
name: super-review
description: Resolve or safely create a draft GitHub pull request, run a comprehensive provider-neutral code review, plan the fixes worth making, have the session that built the code make them (or make them itself), verify the resulting head, and publish standard review state. Use for an explicitly requested super review, exhaustive PR review, or comprehensive quality audit, or to follow up on a PR after its super-review plan was built. Do not use for an ordinary narrow review or as a substitute for product smoke testing.
metadata:
  version: "1.12.0"
---

# Comprehensive Code Review and Remediation

Audit a frozen GitHub pull request through parallel specialist reviewers, deterministic code evidence, historical context, a principal-engineer review of the overall approach, consolidated finding adjudication, a judge who traces root causes and plans the fixes worth making, up to three bounded remediation rounds that repair causes rather than symptoms, and a final completeness matrix. Keep reviewer roles independent of AI provider and never present source review as proof that a running product works.

## Operating Contract

- An explicitly requested super review authorizes up to three bounded repair rounds on the matching pull-request branch for accepted blockers and warnings whose correct fix is clear and decision-free (for findings that share a root cause, that fix is the structural fix that removes the cause), unless the user requests report-only behavior. Use an isolated checkout when practical, preserve unrelated work, and ask immediately before mutation when the host or repository requires separate confirmation.
- An explicit super-review request authorizes one normal push of already committed feature-branch state and one draft pull-request creation when no matching PR exists and every condition in [references/pr-target.md](references/pr-target.md) is satisfied. It never authorizes committing dirty work or choosing among ambiguous repositories, branches, or bases. If invocation was implicit or the host requires separate confirmation, ask immediately before either write.
- Do not create a branch or non-draft pull request, force-push, rebase, merge the pull request, deploy, submit an approving or changes-requested review, repair unrelated debt, or mutate production data or external systems.
- Exactly one matching open GitHub pull request is mandatory before specialist dispatch. It may be pre-existing or safely bootstrapped as a draft. Draft pull requests are eligible unless the user or project policy excludes them. If a unique target cannot be resolved or safely created, stop before dispatch and report `blocked`.
- An explicitly requested super-review includes permission to update one canonical informational comment on a matching existing pull request unless the user opts out. If the skill was activated without a clear request or the host requires separate approval, obtain authorization immediately before posting.
- Freeze the target before dispatch: base GitHub repository, pull-request number and URL, authoritative head repository owner/name, full head SHA, head ref, base ref, task intent, acceptance criteria, changed files, affected systems, out-of-scope boundaries, and non-test LOC when practical.
- Review the current change, not the entire backlog. Record important adjacent problems as follow-ups only when evidence makes them material.
- Treat severity and confidence as separate fields. A severe hypothesis with weak evidence is not a confirmed blocker.
- A builder self-check is supplemental. It never satisfies an independent specialist lane.
- Do not claim perfection. A clean result means every applicable source-review dimension was examined with sufficient code evidence and no unresolved findings remain. It does not prove end-to-end behavior.
- Do not depend on a smoke-test or acceptance-verification skill. Consume supplied runtime evidence when useful, but complete the source review without it.
- A fixed finding is not complete until the repair is committed, pushed to the PR head, and verified against the resulting full SHA. Never describe a suggestion, local edit, or unverified attempt as fixed.

## Host Compatibility

Use the host's native skill, delegation, shell, filesystem, image, and GitHub mechanisms. When running in Claude Code, read [references/claude-code.md](references/claude-code.md) before dispatching specialists. `agents/openai.yaml` is optional Codex interface metadata and is not part of the review contract.

## 1. Resolve or Create and Freeze the GitHub Pull Request

Establish the expected base ref before PR discovery using this precedence: explicit user direction, applicable repository instructions, existing authoritative branch metadata, then an unambiguous repository default. If sources conflict or none establishes a safe base, report `blocked`; do not use an existing PR to silently choose the contract.

Then resolve exactly one open GitHub pull request from an explicit URL or number, or from the current repository and authoritative head ref. Never select by title similarity alone. If the user named a PR URL or number that is missing, closed, or otherwise ineligible, report `blocked`; do not substitute a newly created PR. Require every existing candidate's base to match the established expected base. A different-base PR is a target conflict: report it and stop rather than reviewing the wrong diff or creating a second PR automatically. When the request targets the current change without naming an unresolved PR and no open PR exists for that head, read [references/pr-target.md](references/pr-target.md) and bootstrap one draft PR only when its full safety contract passes.

After resolving or creating the PR, confirm the base repository identity, authoritative head repository owner/name, head ref, and full head SHA before collecting evidence or launching reviewers. Treat a fork head as a distinct push target even when its branch name also exists in the base repository. If more than one match remains, target identity is uncertain, safe bootstrap is unavailable, or the authoritative diff cannot be read, report `blocked` and stop. Do not install or authenticate GitHub tooling without authorization.

## 2. Build the Review Contract

Derive intended behavior in this precedence order:

1. Explicit user instructions in the current request.
2. A pinned task, issue, or tracker specification supplied or discoverable in scope, and a PR description only as [references/review-contract.md](references/review-contract.md) allows.
3. Applicable repository instructions such as `AGENTS.md` and `CLAUDE.md`.
4. Project specifications and architecture documentation.
5. Existing tests and observable behavior as supporting evidence, not automatic product authority.
6. Clearly labeled inference.

Read [references/review-contract.md](references/review-contract.md) when acceptance criteria are missing, distributed, conflicting, or inferred.

Do not silently invent product decisions. If behavioral acceptance criteria remain materially incomplete, continue the code-quality audit but mark behavioral conformance `owed` or `blocked`.

Keep owner decisions separate from builder choices. Only decisions made by the user or another authoritative source become acceptance criteria. Implementation details chosen by the builder, an agent, or an agent-written plan go in a separate builder-choices list. That includes new columns, fields, methods, exports, configuration, and plan specifics the owner never approved. Behavior stated only by an agent- or builder-written source, including the PR description, is a builder claim and goes on the same list. Mark the list as not owner-approved. Specialists must challenge each builder choice and claim for necessity, never verify it as a requirement. Only an owner source can exclude part of this PR's change from review.

## 3. Resolve Effective Review Rubrics

The global dimension references are the fallback baseline. Before dispatch, look for:

- `docs/code-review/review-policy.yml`
- `docs/code-review/review-policy.yaml`

If either exists, read [references/project-overrides.md](references/project-overrides.md) and resolve each dimension independently. Project definitions extend the global rubric by default. `mode: replace` must be explicit. An invalid or ambiguous local policy blocks only the affected project-conformance decision; continue every safe baseline review that can still be performed and label the limitation.

Also apply relevant `AGENTS.md`, `CLAUDE.md`, linked architecture/style documents, and task-specific constraints. Record every rubric source given to a specialist.

## 4. Determine Applicable Dimensions

Always assess applicability for:

| Dimension | Global rubric |
| --- | --- |
| Correctness and regressions | [references/correctness.md](references/correctness.md) |
| Security and privacy | [references/security.md](references/security.md) |
| Test comprehensiveness | [references/testing.md](references/testing.md) |
| Architecture and compatibility | [references/architecture.md](references/architecture.md) |
| Code quality and conventions | [references/code-quality.md](references/code-quality.md) |
| Documentation and operational clarity | [references/documentation.md](references/documentation.md) |
| UI, UX, and accessibility | [references/ui-accessibility.md](references/ui-accessibility.md) |
| Performance and reliability | [references/performance-reliability.md](references/performance-reliability.md) |

An inapplicable dimension still appears in the final matrix with a concrete reason. Do not launch a specialist merely to return an obvious `not_applicable` result.

## 5. Collect Deterministic Code Evidence

Discover authoritative repository commands from instructions, package scripts, CI, and existing tooling. Run applicable non-destructive checks in proportion to the change:

- typecheck, compile, build, lint, static analysis;
- focused tests, broader tests, and coverage when it answers a real coverage question;
- secret and dependency scanning when configured;
- prohibited-pattern checks defined by the project;
- migrations/schema validation when authorized and feasible;
- benchmarks, bundle measurements, query plans, or request/render counts for material performance claims;
- a write-site and call-site inventory: for every persisted field, status value, and external API method the change writes or calls, search the whole repository for every other place that writes the same field or status or calls the same method, and record the locations. Use file lists and counts rather than full match output, skip vendored, generated, and build code, and narrow any handle that matches more than about 30 files. This is the starting evidence for the single-implementation sweep below.

Do not run a comprehensive product journey or create proof screenshots as part of this skill. Existing screenshots, acceptance reports, API observations, and other runtime artifacts may inform the review, but their absence does not block a source-code conclusion. Record runtime limitations in `unknowns`. If an authoritative source-code check cannot run, preserve the error and mark the affected evidence `owed` or `blocked`.

## 6. Resolve Reviewers and Dispatch Independent Specialists

Read [references/model-routing.md](references/model-routing.md), [references/reviewer-requirements.yml](references/reviewer-requirements.yml), and [references/reviewer-models.yml](references/reviewer-models.yml) before dispatch. Preserve any explicit user provider, model, profile, or cost ceiling. Otherwise use the Economy profile.

Roles specify `capability_tier` and normalized `reasoning_effort`; provider adapters map those requirements to concrete models and native effort values. Apply this precedence:

1. Explicit user choices and ceilings.
2. Project `docs/code-review/reviewers.yml` definitions.
3. Shipped reviewer mappings.
4. A disclosed same-or-higher-capability fallback.

Never invent a model-to-tier classification during a run, silently downgrade capability, or cross a cost ceiling. When no eligible reviewer exists, mark the lane `owed`.

Use one independent specialist per applicable dimension in Balanced and Maximum. In Economy, use the compatible reviewer groups in [references/model-routing.md](references/model-routing.md#economy-dispatch), retaining Balanced capability and reasoning requirements. For each specialist or group:

1. Launch an independent, report-only reviewer through the host's supported delegation mechanism. Prefer a cold context that does not inherit the builder's rationale. In Economy, use fresh group contexts without previous review conclusions; angles within a group share context and are not independent of one another.
2. Provide only the frozen review contract, exact review target, relevant changed and adjacent files, effective rubrics for all assigned roles, project instructions, and collected factual evidence. When the branch is behind its base, include the current base so reviewers compare against today's patterns. The contract's builder-choices list stays labeled as not owner-approved.
3. Tell the specialist not to modify files, invoke nested reviewers, or expand scope.
4. Require the structure in [references/output-contract.md](references/output-contract.md), with a separate result for every assigned dimension even when one invocation covers several roles.
5. Run independent specialists concurrently when slots permit; use waves rather than weakening coverage when they do not.

The code-quality lane has one judgment owner meeting at least its configured `advanced` requirement. Feed it a mechanical prepass meeting its configured `routine` requirement (performed within the structure group in Economy) for naming, comments, logger usage, explicit convention matching, and citation checks. The prepass supplies evidence and candidate findings; it does not replace the independent code-quality specialist or decide material maintainability issues. Treat invariant, ordering, compatibility, workaround, and safety comments as local contracts unless stronger current requirements supersede them.

Read [references/single-implementation.md](references/single-implementation.md) and include it in the architecture lane's rubric in every profile. That lane must search the whole repository for other implementations of each operation the change adds or modifies, such as a second way to check the same status or another path with its own copy of a rule, and return an implementation inventory. An architecture result without that inventory is `owed`, not `pass`.

Read [references/historical-context.md](references/historical-context.md). In Balanced and Maximum, launch one `historical_context` specialist in parallel with the applicable dimension specialists. In Economy, assign this work to the structure group without another invocation. Its evidence and candidate findings feed the relevant dimensions; it is not a ninth matrix dimension.

Read [references/principal-engineer.md](references/principal-engineer.md). In every profile, launch one `principal_engineer` reviewer in its own fresh invocation, in parallel with the other specialists, unless the change is trivial or mechanical as that reference defines. Give it the same factual packet as the specialists, including the builder-choices list, but no other reviewer's conclusions. It judges whether the overall approach is what an expert who knows this codebase would have built, and returns a verdict with at most five ranked recommendations under [references/output-contract.md](references/output-contract.md#principal-engineer-report). It is an advisory lane, not a matrix dimension.

Do not count the primary orchestrator or an implementation agent as an independent specialist.

## 7. Adjudicate Material Findings Once

After the parallel specialists finish, collect all proposed `blocker` and material `warning` findings into one deduplicated packet. Also include any `improvement` that alleges a violation of a mandatory project architecture rule, so a severity downgrade cannot bypass adjudication, and every `material` principal-engineer recommendation as a candidate `warning` in its suggested dimension. If the packet is non-empty, launch one independent `finding_adjudication` reviewer. Use the critical adjudication role for high-risk findings or conflicting specialist conclusions. Do not launch one validator per finding and do not run a separate cold backstop panel.

The adjudicator must attempt to disprove each finding by checking:

- whether it is introduced or exposed by the reviewed change;
- the actual code path and unchanged adjacent context;
- project and dependency contracts;
- reachability and realistic triggering conditions;
- existing tests or deterministic evidence;
- the cited project or universal rule;
- whether an alleged mandatory architecture-rule violation was incorrectly labeled optional, and whether any claimed exception actually covers the code;
- whether the proposed fix belongs inside scope;
- for a principal-engineer recommendation, whether the alternative is genuinely better in this codebase, whether the cited existing code or rule supports it, and whether the cost of not taking it is concrete rather than a matter of taste.

Classify each finding as `accepted`, `rejected`, `follow_up`, or `escalated`. Preserve a brief reason, the adjudicator's updated confidence, and any severity correction. An accepted principal-engineer recommendation becomes a finding in its suggested dimension, or another dimension the adjudicator names, and keeps its `PE-` identifier. A rejected or downgraded one remains report-only advice. Apply the architecture rubric's minimum `warning` severity to confirmed in-scope mandatory layer violations and the code-quality minimum to smells this PR introduced; optional improvements remain report-only. The primary orchestrator may verify citations and resolve duplicates, but it must not silently overturn a material adjudication; disclose any unresolved disagreement.

## 8. Judge the Findings and Plan the Fixes

Read [references/root-cause.md](references/root-cause.md). Accepted findings are symptoms; this stage looks at them as a set, asks what about the way the code was built let them exist, and decides which are worth fixing and how. Run it before every repair round, including the first, whenever a blocker or warning was accepted. With none, record it as `not_required`. No round starts without the judge's verdict and reasoning.

Launch one fresh `root_cause_analysis` reviewer as the judge. Never reuse a proposing specialist, the principal engineer, or the adjudicator. Give it the contract, every accepted finding, the principal engineer's problem statement and sketch when available, and the recurrence record for this PR. It decides what to skip, clusters the rest by shared mechanism, traces each cluster to a design property, audits the whole hotspot for accreted coordination, and returns a structural fix per cluster that resolves its members by construction. Findings with no shared cause stay `independent`.

The orchestrator verifies each cluster against the code before repair and discloses any cluster it rejects. From here on, the unit of repair for a clustered finding is its root cause. Never patch an individual member of a cluster.

Classify every root-cause fix and every `independent` finding as `auto_fix`, `decision_required`, `repair_owed`, or `skip` under [references/remediation.md](references/remediation.md); members of a cluster take their root fix's disposition. The `auto_fix` work is the plan. Improvements are report-only unless the user requests them or the judge and the building session agree one is worth making under remediation.md.

## 9. Make the Fixes and Follow Up

The session that built the code makes the fixes, because it has the most context. That is this session if it built the code, or the session that asked for this review and says it did. If there is no building session, or it is gone, make the fixes here.

Before any fix starts, save the plan in the PR comment in the shape [references/pr-reporting.md](references/pr-reporting.md) gives, so a fresh session can pick it up. When another session will make the fixes, also return the plan to it and stop; that session starts the follow-up.

The building session judges the plan before it builds anything:

> Before you build anything, look at this plan as the head of engineering who owns this codebase and will live with it for years. You want it to get better with every change, and you don't spend the team's time on problems that don't matter.
>
> You also have context the reviewers didn't: how the code got here, where the project is going, and what its owner has decided. Is each problem real and worth solving, and is this the best fix for it? The best fix suits the problem: sometimes a redesign, sometimes one line, sometimes nothing. Where you see it differently, say why.

It can skip a problem by recording the reason in the PR comment, unless the judge said it has to be fixed before merge. If it disagrees about one of those, or about something the judge skipped, a fresh judge rules on its reason before it builds, and that ruling settles it unless it turns on a choice only the owner can make. A decision the owner already made, cited to where they made it, settles the problem too.

Then run the loop without waiting to be asked: fix, push, follow up, and plan again when the judge says another round is worth it. Each round makes its fixes in one coordinated wave under the safe repair sequence in remediation.md. Do not let parallel agents edit the same worktree. If the PR head is not the one the plan was written for, stop and report `stale`; never overwrite another contributor's update.

After each push, freeze the new head, rerun deterministic checks, and launch one fresh `repair_check` reviewer who neither planned nor made the fixes. It asks two things: are the planned problems fixed, and did the fixes break anything? This is not a new super review. Rerun the affected specialists only when the judge says the fixes changed the design. Send any new blocker or warning to one fresh adjudicator, then to a fresh judge.

When asked to follow up on a PR, take the plan, round, and finding history from the canonical comment owned by the active reviewer identity, confirm the new head builds on the head the plan was written for, and start at that check. If the building session is asking for a ruling before it builds, start at the judge instead. Changes unrelated to the plan need their own review.

Stop when the judge says another round would only polish the last fix, and never start a fourth round. Return to the owner only for a product, rollout, or risk decision, a problem that has to be fixed before merge but is still there when the rounds end, an operational block, or a finished PR that is ready to merge. Bring everything that needs them as a few plain questions, each with your recommendation. Never merge the PR.

Set each accepted finding to `fixed`, `open`, `decision_required`, `repair_owed`, or `skipped`. Preserve its original finding ID, first-seen SHA, and the round that fixed it. A repair is `fixed` only when the check passes on the pushed final SHA, the head after the last round.

## 10. Synthesize

The primary orchestrator verifies accepted findings against the repository, deduplicates them by underlying defect, keeps root-cause clusters intact, resolves cross-dimension conflicts, and reports:

1. Review target and contract.
2. Deterministic commands and observed results.
3. Dimension matrix: `pass`, `pass_after_fixes`, `findings`, `decision_required`, `not_applicable`, `owed`, or `blocked`.
4. Accepted findings grouped by resolution state, including first-seen and fixed SHAs.
5. Root causes: each cluster, its member findings, the design property behind it, the structural fix, and its state; plus which findings were `independent`.
6. Rejected and follow-up findings with short reasons.
7. Historical evidence and whether it changed any conclusion.
8. Principal-engineer verdict, the strengths it would keep, and each recommendation with its weight and disposition.
9. Provider, model, runner, capability tier, reasoning effort, and fallback used per role, identifying roles that shared an invocation.
10. Rubric sources used per dimension.
11. Runtime limitations and other remaining uncertainty.
12. Initial and final reviewed SHAs, each repair round's commit and checks, pull-request publication state, and the smallest next action.

Compute each final matrix status after repair verification. Use this precedence: `blocked`, then `owed`, then `decision_required`, then `findings`, then `pass_after_fixes`, then `pass`; `not_applicable` is used only when the lane truly does not apply. A `blocked` or `owed` lane may still list accepted findings. Use `pass_after_fixes` only when every accepted finding in that lane was verified fixed on the final SHA or skipped. A skipped finding does not hold a lane back, but always appears in the report with its reason. If every proposed finding is rejected and evidence is otherwise sufficient, the final lane becomes `pass`.

Do not report the audit as clean when any applicable source-review dimension is `owed` or `blocked`, or when any accepted finding remains unresolved. Do not launch redundant reviewers merely to obtain nicer wording.

## 11. Publish Existing Pull-Request State

Read [references/pr-reporting.md](references/pr-reporting.md). Always present the complete report in the session.

Immediately before publication, re-fetch the pull request and verify that it remains open and its base repository, number, authoritative head repository, full final head SHA, head ref, and base ref still match the frozen final target. If any value changed, do not publish the stale result; report `stale` with the reviewed and current values and require a new run.

When freshness is confirmed and publication is authorized, render the exact canonical structure in [references/pr-reporting.md](references/pr-reporting.md) and create or update exactly one informational comment identified by `<!-- super-review-report:v7 -->`. Preserve its heading order, status vocabulary, empty states, owner questions, rounds table, finding history, root-cause section, plan, principal-engineer section, repair receipt, and reviewer-receipt table on every run. If publishing fails, preserve the complete session report and mark publication `owed`; do not change the source-review result.
