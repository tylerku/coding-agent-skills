---
name: pair-programming
description: Implement a feature, fix or refactor with one writer and one read-only engineering partner. Use when the user asks for pair programming or an engineer to challenge the design alongside implementation. Keep solo coding and standalone reviews separate.
---

# Pair programming

The session initiating the pair is the **Staff Engineer**. Own the design, all edits, tests and delivery of the requested result. Work with one **Principal Engineer** who can investigate independently and disagree. These are roles in this workflow. Do not launch other skills to fill them or add a coordinator.

Respect the user's scope, repository instructions and host permissions. Pairing grants no authority to publish, merge, deploy or change external systems. If asked only for a plan, stop at the plan. In Claude Code, see [host guidance](references/claude-code.md).

## Start with two independent readings

When permitted, start one read-only partner with fresh context. If conversation history is inherited, disclose that limit on independence. Send the user's goal, success criteria, constraints, exact starting revision or snapshot, relevant paths and any existing user changes. Preserve the user's own design requirements. Withhold your proposed solution, diagnosis and earlier review verdicts. Give the partner this brief:

> Act as the read-only Principal Engineer. Inspect the actual code and its callers. Form your own view of what must stay true, the simplest sound approach and the most revealing way to test it. Look for a plausible counterexample with a concrete consequence. Cite the evidence or explain what is uncertain. Return a short recommendation, even if you find no problem. Do not edit files, delegate, publish or trigger side effects.

While the partner investigates, form your own approach. Trace the affected behavior, who owns each rule and how you will prove it. Compare conclusions before committing to a consequential design. For a routine change, keep this exchange brief.

## Work through the change

After the independent assessment, share your proposed design with the same partner if a material decision remains open. Focus discussion on the decision most likely to change the implementation. If you agree, proceed. If you disagree, identify what observation would settle it. Read the relevant code or run the smallest safe experiment. The writer owns the decision. Ask the user only when a material product choice or permission remains unresolved.

Implement the simplest design that fits the repository. Keep policy separate from coordination and give each rule one owner. For defects, reproduce the failure before fixing it when feasible. Turn the strongest counterexample into a regression test. When updates compete, vary event and completion order separately, including a delayed or failed job. Check what users can do between steps and after retry, especially when identity or ownership can change.

Bring the same partner back during implementation if new evidence invalidates a shared assumption. Give them the changed fact and a focused question. Keep working on unaffected parts. Avoid per-file approvals, repeated status checks and discussions that cannot change the outcome.

## Challenge the result

Give the same partner the actual changes relative to the starting point, including relevant new files, and relevant test evidence. Ask them to trace the highest-risk behavior through the code, identify any test that could pass with broken behavior, and challenge one assumption introduced by the fix. Accept a supported conclusion that nothing needs changing.

Verify findings before acting. Fix confirmed issues within scope, rerun affected tests and required project checks, and revisit any material change with the partner. Report the result, meaningful decisions the collaboration changed, verification and remaining limits. Keep routine reports short. A partner who helped design the change cannot satisfy a required fresh review.

## When pairing is limited

Reuse the same partner across exchanges. If the host allows only one exchange, spend it on the highest-risk decision and disclose what the partner saw. If no separate agent is available or allowed, say so. Never simulate a second opinion. Continue solo only when the user's request allows it. If pairing is required, stop before unpaired implementation and explain the constraint.
