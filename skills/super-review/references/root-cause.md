# Root-Cause Analysis

Adjudication answers "is each finding real?" one finding at a time. This stage answers a different question about the accepted set as a whole: "what about how this code was built let these defects exist?" When several accepted findings come from one design problem, repairing them one by one adds a guard, flag, listener, or special case per finding. Each patch is locally reasonable. Together they grow into a mechanism nobody designed, and that mechanism produces the next round of findings. Repair the design, not the symptoms.

This is a separate stage from adjudication. The adjudicator is told to disprove findings individually. Root-cause analysis combines established findings into a claim about the design, so it runs only on findings that have already survived adjudication.

## When it runs

Run it before every repair round, including the first, whenever at least one blocker or warning was accepted. Otherwise record it as `not_required` with the reason.

## Who runs it

Launch one fresh `root_cause_analysis` reviewer, called the judge. Do not reuse any specialist that proposed the findings, the principal engineer, or the adjudicator. It is read-only and does not edit files.

Give it:

- the frozen contract, including acceptance criteria and the builder-choices list;
- every accepted finding with its proof, location, and remediation, plus accepted improvements and principal-engineer recommendations as supporting evidence only;
- the principal engineer's problem statement and independent sketch, if that lane ran;
- the recurrence record: earlier repair-round commits and the findings each one fixed, the earlier canonical super-review comment's finding history if one exists, and `git log` on this PR's branch for commits whose messages or diffs show review-driven fixes in the same files;
- read access to the repository at the current frozen head.

## Judge first

Before designing any fix, look at the findings as the head of engineering who owns this codebase and will live with it for years. You want it to get better with every change, and you don't spend the team's time on problems that don't matter.

- **Is each problem worth fixing?** A finding can be true and still not matter. Weigh who would really run into it, what it would cost them, and what the fix would add to the code. "Skip it" is a real answer. Harmful input from an attacker still counts as real. Ask the same of latent members.
- **Does it have to be fixed before the PR merges?** Answer for each finding worth fixing, not for its root cause. If yes, the building session can't skip it without a fresh judge's agreement or a decision the owner already made.
- **What is the best fix?** It suits the problem: sometimes a redesign, sometimes one line. When a product decision would remove the problem altogether, escalate that decision instead of building around it.
- **Is the code converging?** When the PR has earlier fixes, ask whether each round leaves the code simpler and more coherent or is accumulating patches. Weigh the earlier fix diffs and how production lines, refs, flags, special cases, and duplicated state have changed. Replacing an earlier patch with a deeper fix is convergence; fixes stacking on fixes, rounds undoing each other, and design or behavior changes made without the owner are not.
- **Is another round worth it?** After the first, ask whether it would make the code meaningfully better or only polish the last fix. When the last round broke something, look for the smallest fix that clears it first.

Return `proceed`, `replace` (the plan replaces earlier patches instead of adding to them), `escalate` (an owner decision comes first), or `stop`, with your reasoning, the findings to skip and why, the findings that have to be fixed before merge, and whether the fixes change the design enough that the affected specialists should review it again. Then apply the method below to what is worth fixing.

When the building session asks for a ruling, a fresh judge rules on its reason the same way, and escalates only what the owner alone can decide.

## Method

1. **Cluster by mechanism, not by file or dimension.** Two findings belong together when the same design property allows both, even if they come from different lanes or files. Findings in the same file can have unrelated causes. Record findings that share no cause as `independent`.
2. **Ask why until you reach the design.** For each cluster, ask why the code permitted each defect, and keep asking until the answer is a property of the structure rather than a missing line. Stop at the first answer that would prevent every member if it were changed. Typical root causes:
   - one concern owned by several places, such as state copied into two components, or a result handled in two code paths;
   - coordination through side channels, such as page-wide listeners, timers, refs, or flags that components use to stay out of each other's way;
   - an invariant enforced per caller instead of at a choke point;
   - the same operation implemented in several places, such as several paths each with their own copy of a check, or several writers of the same status, so a rule lands in some copies and not others (see [single-implementation.md](single-implementation.md));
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

## Output

Return the record in [output-contract.md](output-contract.md#root-cause-report). The orchestrator verifies each cluster against the code before relying on it and must disclose any cluster it rejects.

## How the result changes repair

- The unit of repair for a clustered finding is its root cause, not the finding. Whoever makes the fixes receives the root-cause record (cause, target design, members as acceptance checks, latent members, tests to keep and add), not the member findings as a to-do list.
- Do not patch an individual member of a root-cause cluster. If the root fix is `decision_required` or `repair_owed`, its members take the same state and wait, except for a part the judge agrees stands on its own. Ask the owner one question framed around the root cause and its options, not one question per finding.
- `independent` findings are repaired individually under the normal repair discipline.
- Disposition for root fixes is defined in [remediation.md](remediation.md#root-cause-fixes).
