# Root-Cause Analysis

Adjudication answers "is each finding real?" one finding at a time. This stage answers a different question about the accepted set as a whole: "what about how this code was built let these defects exist?" When several accepted findings come from one design problem, repairing them one by one adds a guard, flag, listener, or special case per finding. Each patch is locally reasonable. Together they grow into a mechanism nobody designed, and that mechanism produces the next round of findings. Repair the design, not the symptoms.

This is a separate stage from adjudication. The adjudicator is told to disprove findings individually. Root-cause analysis combines established findings into a claim about the design, so it runs only on findings that have already survived adjudication.

## When it runs

Run it after initial adjudication, and again before every later repair round, when any of these hold:

- Two or more accepted blockers or warnings exist.
- An accepted finding touches code that an earlier repair round, an earlier super-review run, an earlier auto review, or an earlier review comment on this PR already repaired. This is a recurrence: the area has been patched before and is still producing defects.
- Post-repair verification proposes a new finding in code a repair round just changed.
- Repair is about to run on a PR whose history already has review-driven fix commits (auto reviews, earlier super-review runs, review-comment fixes).

Otherwise record it as `not_required` with the reason. A single isolated finding with no recurrence still gets the repair discipline in [remediation.md](remediation.md), including "fix the class, not the instance."

## Who runs it

Launch one fresh `root_cause_analysis` reviewer. Do not reuse any specialist that proposed the findings, the principal engineer, or the adjudicator. It is read-only and does not edit files.

Give it:

- the frozen contract, including acceptance criteria and the builder-choices list;
- every accepted finding with its proof, location, and remediation, plus accepted improvements and principal-engineer recommendations as supporting evidence only;
- the principal engineer's problem statement and independent sketch, if that lane ran;
- the recurrence record: earlier repair-round commits and the findings each one fixed, the earlier canonical super-review comment's finding history if one exists, and `git log` on this PR's branch for commits whose messages or diffs show review-driven fixes in the same files;
- read access to the repository at the current frozen head.

## Method

1. **Cluster by mechanism, not by file or dimension.** Two findings belong together when the same design property allows both, even if they come from different lanes or files. Findings in the same file can have unrelated causes. Record findings that share no cause as `independent`.
2. **Ask why until you reach the design.** For each cluster, ask why the code permitted each defect, and keep asking until the answer is a property of the structure rather than a missing line. Stop at the first answer that would prevent every member if it were changed. Typical root causes:
   - one concern owned by several places, such as state copied into two components, or a result handled in two code paths;
   - coordination through side channels, such as page-wide listeners, timers, refs, or flags that components use to stay out of each other's way;
   - an invariant enforced per caller instead of at a choke point;
   - the same operation implemented in several places, such as several payout paths each with their own hold check, or several writers of the same status, so a rule lands in some copies and not others (see [single-implementation.md](single-implementation.md));
   - logic in the wrong layer, so each caller reimplements part of it;
   - an implicit ordering or lifecycle assumption that callers can violate;
   - a data model that can represent invalid states, so every reader needs a guard;
   - a missing abstraction that the code works around in several places.
3. **Audit the hotspot as a whole.** Read the whole module or flow the cluster sits in, not just the cited lines. Count the moving parts that coordinate the same concern: refs, flags, counters, timers, listeners, duplicated state, and conditionals that mention another component's state. Note which of them exist only to patch earlier findings. Rising counts across repair commits are strong evidence of accretion.
4. **Design the structural fix.** Describe the target design concretely: which single owner holds each piece of state, the one path each event takes, the enforcement point, and what gets deleted. Prefer a fix that removes code. When the cause is a builder choice or claim that no owner decision needs, offer removing it alongside making it correct, state the cost of each in production lines and coordination state, and recommend the cheaper option that still serves the owner's goal. Then show, member by member, how each finding is resolved by construction under that design, and name any member that still needs its own targeted change.
5. **Find the latent members.** List other defects the same cause would produce that no reviewer reported yet. The structural fix should resolve those too, and the repair needs tests for them.
6. **Bound the change.** State the expected diff size, the files involved, the existing tests that already pin the behavior the fix must preserve, and the new tests the fix needs. Separate code this PR introduced or changed from pre-existing code outside the PR.
7. **Name the decisions.** If the target design requires a product, data, API, or ownership choice the contract does not settle, state the exact question and the options. Do not choose for the owner.

Evidence standard: every root-cause claim cites the code that shows the shared mechanism and explains, for each member, how that mechanism produced it. A cluster held together only by topic ("all about focus") is not a root cause. If the claimed cause would not have prevented a member, drop that member from the cluster.

## Convergence verdict

Whenever a repair round follows an earlier one, or the recurrence record shows earlier review-driven fixes, step back before designing any fix, as a senior engineer would, and judge whether this PR's code is converging: is each round of fixes leaving it simpler and more coherent, or accumulating patches? Weigh the earlier fix commits and their diffs, the new findings, and how production lines, refs, flags, special cases, and duplicated state in the repaired areas have changed. Replacing an earlier patch with a deeper, simpler fix is convergence; fixes stacking on fixes, complexity growing without reason, rounds undoing each other, and design or behavior changes made without the owner are not. Use your judgment, and let the verdict shape the target design: `proceed`, `replace` (the target design replaces the earlier patches instead of adding to them, even if that undoes part of them), `escalate` (an owner design or behavior call), or `stop`, with your reasoning.

## Output

Return the record in [output-contract.md](output-contract.md#root-cause-report). The orchestrator verifies each cluster against the code before relying on it and must disclose any cluster it rejects.

## How the result changes repair

- The unit of repair for a clustered finding is its root cause, not the finding. The implementation wave receives the root-cause record (cause, target design, members as acceptance checks, latent members, tests to keep and add), not the member findings as a to-do list.
- Do not patch an individual member of a root-cause cluster. If the root fix is `decision_required` or `repair_owed`, its members take the same state and wait. Ask the owner one question framed around the root cause and its options, not one question per finding.
- `independent` findings are repaired individually under the normal repair discipline.
- Disposition for root fixes is defined in [remediation.md](remediation.md#root-cause-fixes).
