# Bounded Remediation

The review and repair phases have different responsibilities. Independent specialists find and adjudicate defects, root-cause analysis groups them by the design property that produced them, the judge decides what is worth fixing, and one coordinated implementation pass per round, made by the building session when there is one, repairs only work whose intended result is already established. When findings share a root cause, the cause is what gets repaired.

## Disposition

Assign exactly one disposition before editing to every root-cause fix from [root-cause.md](root-cause.md) and to every accepted blocker and warning that is `independent`. A member of a root-cause cluster takes its root fix's disposition and is never dispositioned on its own.

- `auto_fix`: the defect is reachable, the required behavior is established by an explicit requirement or unambiguous compatibility invariant, the fix that removes the cause is clear (for an `independent` finding, normally the smallest correct fix; for a cluster, the structural fix), the change remains within the PR's intent, and sufficient verification can run.
- `decision_required`: more than one materially different product, architecture, security, data, compatibility, rollout, or ownership choice could reasonably resolve the finding, or the authoritative requirement is missing or conflicting.
- `skip`: the finding is real but not worth fixing. The judge, or the building session, can skip a small finding by recording the reason. Skipping a serious one takes both the building session and a judge, or a decision the owner already made; with no building session it is `decision_required`. A finding is never dropped silently.

  Serious means it would realistically harm users, data, money, or security, weighing how likely it is against how bad it would be. A blocker label or a possible but very unlikely chain of events isn't enough; something an attacker could trigger is. Decide it for each finding, not for its root cause.
- `repair_owed`: the correct fix is clear but branch permission, environment, dependency access, or required verification prevents completing and pushing it safely.

Do not auto-fix an improvement unless the user explicitly includes improvements, or the judge and the building session agree on a fix of a few lines to something this PR introduced. A smell this PR introduced is a warning: `auto_fix` when the refactor stays within the PR's code, otherwise `decision_required`. Do not use confidence alone to decide repairability.

Principal-engineer suggestions and owner questions are never repaired. An accepted principal-engineer finding that changes the overall approach, such as restructuring, re-homing logic, or redesigning a schema or API, is normally `decision_required` because it chooses among materially different designs. It is `auto_fix` only when the better approach is already established, for example by replacing a reimplementation with the existing in-repo capability it duplicates, or by applying an explicit project rule. When an accepted principal-engineer finding is a member of a root-cause cluster, the root fix's disposition under [Root-cause fixes](#root-cause-fixes) governs instead. Verify a repaired principal-engineer finding through its assigned dimension; do not rerun the principal engineer after repairs.

## Root-cause fixes

A root fix restructures code to remove the design property behind several findings. It is not an optional approach preference like a principal-engineer suggestion: it is the repair for accepted defects. Size alone never makes it `decision_required`.

- `auto_fix` when the cause lies in code this PR introduced or changed, the target design preserves every acceptance criterion and established behavior other than the defects, and it needs no product, data, public API, or ownership choice. Rewriting the PR's own new code into a single owner, a single path, or one enforcement point normally qualifies.
- `decision_required` when the target design must choose behavior the contract does not settle, changes a one-way door such as persisted schema, a public API, or an event format, or requires restructuring pre-existing code outside the PR beyond what adapting to the fix needs. Ask one question framed around the root cause, with its options and what each resolves; do not ask per finding.
- `repair_owed` on the same operational grounds as any other repair.

Findings labeled pre-existing or possibly deferred are `decision_required` unless skipped.

Removing a builder choice or claim that changes user-visible behavior is always `decision_required`: ask "remove X, or keep it and fix it at cost Y?"

While a root fix is `decision_required` or `repair_owed`, its members wait in the same state, except for a part the judge agrees stands on its own. Do not patch a member in the meantime: a stopgap on a structure about to be replaced is the patchwork this stage exists to prevent. If a member is a blocker that cannot wait, say so in the question so the owner can weigh it.

Examples that are normally `auto_fix` when supported by the repository contract include introduced type errors, missing error handling with established behavior, stale-cache invalidation, logger-policy violations, accessible labels, clearly missing regression tests, and direct violations of an explicit convention.

Examples that normally require a decision include competing rollout strategies, unresolved timezone or data ownership policy, public API compatibility choices without a declared migration contract, destructive schema changes, security-policy changes, and fixes that materially expand feature scope. A technically difficult fix may still be `auto_fix` when its required outcome is unambiguous; a small edit may still require a decision when it chooses behavior.

## Safe repair sequence

1. Confirm the PR remains open at the head this run last froze: the initial head for round 1, the previous round's pushed commit afterwards. Record the authoritative head repository owner/name as well as the head ref, and confirm that exact target is writable without force.
2. Prefer a clean isolated worktree or detached checkout at that exact SHA. Never mix repairs with unrelated local changes.
3. Implement all of the round's `auto_fix` findings in one coordinated wave, including focused tests and documentation required by those fixes, following the repair discipline below.
4. Run the smallest authoritative focused checks for each repair, followed by broader checks required by the repository or affected surface.
5. If verification fails, allow one bounded diagnostic correction inside the same wave. If it still fails, mark the finding `open` or `repair_owed` and do not push a knowingly failing repair.
6. Re-fetch the PR head immediately before push. Push one ordinary commit per round, plus a merge of the base when the fixes need it, to the exact head repository and head ref only when it still equals the head this run last froze. For a fork PR, never mistake a same-named branch in the base repository for the contributor's head branch. Never force-push or overwrite an intervening update.
7. Confirm the PR head now equals the pushed repair commit, freeze it as the round's head, and run the follow-up check. After the last round, that head is the final SHA.

## Repair rounds

An explicit super review may run up to three repair rounds. Each follows the safe repair sequence above and starts only after the judge returns a verdict with reasoning under [root-cause.md](root-cause.md#judge-first); without one, its repairs are `repair_owed`. `escalate` makes the affected repairs `decision_required`, and `stop` ends repair with what remains `open`.

- **Round 1** repairs the plan from the initial adjudication and judgment.
- **Rounds 2 and 3** run only when the follow-up check found a new blocker or warning, or a planned problem that is not fixed, and the judge says another round is worth it. A finding in code a round just changed often means that round treated a symptom; the judge weighs it together with what earlier rounds fixed there. Earlier `decision_required`, `repair_owed`, and `skipped` findings stay as they are unless new evidence changes them.
- **Stop** when the judge says so, when no `auto_fix` work remains, or after the third round. If something serious is still broken after the second round, start a third only when a small, contained fix clears it; otherwise go to the owner. A user may set a lower limit; a higher one needs an explicit instruction.
- **Keep the history.** Record each round's repair commit, checks, verifiers, and the findings it fixed, so the report shows which round resolved what.

When isolation is unavailable, use the existing checkout only if it is clean, exactly matches the PR head, and contains no unrelated user work. Record the chosen repair workspace and push target.

## Repair discipline

A repair that only patches the reported instance tends to move the defect rather than remove it. Before and during the repair wave:

- **Design before code.** For each root fix, write the target design into the repair receipt before editing: the single owner of each piece of state, the one path each event takes, the enforcement point, and what will be deleted. Map every member finding and latent member to how the design resolves it. Then implement that design.
- **Shrink accreted mechanisms.** When the cause is accretion, the repair should remove refs, flags, timers, listeners, duplicated state, or special cases, not add more. If the repair diff increases the number of mechanisms coordinating the concern, stop and revisit the design before pushing.

- **Map the blast radius first.** Before editing, list every caller of the function, query, or rule being changed, and every other entry point that enforces the same invariant. Record the list in the repair receipt.
- **Fix the class, not the instance.** When a finding is one path missing a guard or applying a rule inconsistently, check every path of the same shape. Repair each one inside the PR's scope, or record it as a follow-up. Do not fix only the path a reviewer happened to name, and do not extend the fix to paths the judge would skip.
- **Prefer one enforcement point.** When an invariant spans many callers, enforce it at a single choke point the callers cannot bypass, such as a guarded adapter, an owning service method, or a database constraint. Add per-caller guards only where no shared choke point exists, and say so.
- **Check both sides of every changed condition.** For each predicate the repair adds, narrows, or widens, state what it now admits and what it now rejects. Confirm that neither side opens a new failure, such as a guard that stops one wrong action but also blocks a legitimate one.
- **Test the real flow.** Build test fixtures from the order of operations the code actually runs, not from the state the repair assumes. Each repair needs at least one assertion that fails if the repair is reverted. A test that pins a state production never reaches does not verify the repair.
- **Document after verifying.** Update documentation only after the repair's tests and any runtime evidence show the behavior it describes. Do not describe intended behavior as fact.
- **Review the repair diff before pushing.** Read the complete repair diff as a reviewer would, looking for newly introduced duplication, layering violations, stray edits, and conditions that conflict with existing definitions of the same rule.

## Verification and lifecycle

Retain the original finding ID across every state:

- `fixed`: pushed final SHA contains the repair, authoritative checks pass, and the follow-up check confirms the defect is resolved without an introduced material regression. For a root fix, verifiers also confirm the cause itself is gone (for example, one owner instead of several), that every member and latent member is resolved, and that each has a test that fails without the fix. A member resolved while the cause remains is not a fixed root cause.
- `open`: the finding remains, the repair attempt failed, or the last allowed round exposed a new accepted defect.
- `decision_required`: no edit was made because a human decision is necessary.
- `skipped`: real, but not worth fixing; the reason and who decided are recorded.
- `repair_owed`: no complete pushed and verified repair was possible for an operational reason.

Record the first-seen SHA, original evidence, root-cause ID when clustered, disposition reason, repair summary, repair round and commit when present, verification evidence, and final state. Fixed history remains visible in the canonical report so reviewers can distinguish a clean original review from a clean result achieved through remediation.
