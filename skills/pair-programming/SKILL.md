---
name: pair-programming
description: Pair on a coding task with the staff-engineer skill and one read-only Principal Engineer. Use when the user explicitly requests pair programming or an engineering partner throughout design, implementation and testing.
---

# Pair programming

## Start the pair

The initiating session is the **Staff Engineer** and sole writer. Before planning, load the installed `staff-engineer` skill by name and read its full `SKILL.md` in this session. Apply it throughout planning, implementation, testing and verification. This skill supplies the collaboration rules. Do not start another writer, coordinator or nested workflow.

If `staff-engineer` is missing or still forbids all delegation, pause pairing and identify which installation needs updating. In Claude Code, follow [the host guidance](references/claude-code.md).

Respect the user's scope, repository rules and host permissions. Pairing grants no authority to publish, merge, deploy or change external systems. Stop at the requested stage.

## Form independent views

Start one read-only **Principal Engineer** with fresh context when permitted. Give them the original goal, success criteria, constraints, starting revision or snapshot, relevant paths and existing user changes. Preserve the user's design requirements. Withhold your own diagnosis, proposed solution and earlier verdicts until they form an opinion. If context is inherited, disclose the limit on independence.

> Inspect the code and its callers independently. Name the rule that must hold, the simplest viable approach and a concrete way it could fail. Cite evidence and distinguish uncertainty. Flag consequential discoveries promptly. Stay read-only throughout. Do not edit, delegate, publish or trigger external effects.

Investigate in parallel. Compare approaches before committing to a consequential design. Share your proposed approach and ask the partner to challenge the assumption most likely to change it. For planning-only requests, resolve the design questions and return the plan here.

## Work side by side

Keep the same partner involved from the first edit through verification. Scale exchanges to decisions, without fixed counts or per-file approvals.

- **While you implement**, give the partner a focused investigation that can influence the work in progress. For example, while you change a write path, have them trace competing writers, downstream readers and what happens on retry. Ask for evidence and a test that would expose a wrong assumption. Continue independent work while they investigate.
- **At meaningful milestones**, share the actual change and what remains uncertain. Have the partner check the relevant behavior before other work relies on it. Settle consequential questions before building on that decision. Combine checkpoints on small tasks.
- **When assumptions change**, share the new evidence promptly. Redirect the partner to the affected path while you continue unaffected work. Resolve disagreements with code, a reproduction or the smallest safe experiment. The writer owns the decision. Escalate only material choices or permissions the user must resolve.
- **While you test**, have the partner derive expected behavior independently, then examine the tests for a broken implementation that could still pass. Turn credible gaps into focused checks. Give the partner the next useful question when one exists. Avoid busywork and status polling.

## Finish together

Give the partner the complete diff relative to the starting snapshot, relevant new files and test results. Ask them to trace the highest-risk behavior and challenge one assumption introduced by the solution. Verify findings, address confirmed issues in scope and recheck material fixes together. A supported conclusion that no change is needed is valid.

Report the outcome, any decision pairing changed, actual verification and remaining risks. The partner helped design the change and cannot satisfy a required fresh review.

## If the host limits collaboration

Use focused sequential exchanges with the same partner if parallel work is unavailable. If only one exchange is possible, use it for the highest-risk decision and disclose the missing coverage. If the partner cannot be started or resumed, report that limitation. Never simulate a partner or quietly rotate in a replacement. Continue alone only when the user allows it.
