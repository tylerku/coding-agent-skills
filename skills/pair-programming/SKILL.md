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

Start one read-only **Principal Engineer** with fresh context when permitted. Give them the goal, success criteria, constraints, starting snapshot, relevant paths and existing user changes. Preserve the user's design requirements. Withhold your diagnosis, proposed solution and earlier verdicts until they form an opinion. Disclose inherited context that limits independence.

Include the writer's agent ID or name, the available messaging tool and the following standing brief in the partner's initial task.

> Inspect the code and callers independently. Tell me what must stay true, your simplest approach and a concrete way it might fail. Message me directly whenever you need context, see a consequential risk or have a better approach. Raise it while I can still change direction, even mid-task. Point to the code, explain the consequence and suggest a test or alternative. Push back when evidence warrants it, even if that means proposing a different design. Say when the approach holds up. Stay read-only, do not delegate, and keep communication within the pair.

Investigate in parallel. Compare approaches and challenge the most consequential assumption before committing to a design. For planning-only requests, return the resulting plan here.

## Talk throughout implementation

Use the host's actual agent messaging tools in both directions. Keep the same partner's ID. When available in Codex, use `send_message` for live updates and `followup_task` for questions that require a response even if the partner’s turn has ended. Either engineer can open a discussion. Check incoming questions before dependent work and answer them directly. A sent message alone does not resolve a concern.

- **First implementation.** As soon as a meaningful piece exists, send the actual diff or shared file locations and identify the current version. Get the partner's assessment of the code against its callers before repeating the pattern or building on it. Is the rule in the right place? Does the implementation discard evidence, duplicate a decision or add an unnecessary abstraction? Change direction early when warranted.
- **While coding.** Give the partner a concrete investigation that can influence the next decision. Share changed assumptions and meaningful increments as they happen. Continue unrelated work while the partner traces risks. Recheck earlier feedback against the latest edits. Combine exchanges on small changes. Avoid quotas, per-file approvals and polling.
- **While testing.** Have the partner derive expected behavior independently, then challenge which broken implementation could still pass. Turn credible gaps into focused checks.

## Resolve disagreements

Pause only work that depends on the disputed assumption. Reply with the relevant constraint or counterexample. Let the other engineer question it and propose a simpler alternative. Identify what would distinguish the options, inspect the code or run the smallest safe experiment, then share the result. Reopen the decision if evidence changes.

The writer owns the decision. Tell the partner what you chose and why, including any remaining uncertainty. Stop debating once the evidence settles the question or further discussion cannot change the decision. Escalate only material choices or permissions the user must resolve.

## Finish together

Send the complete diff against the starting snapshot, relevant new files and test results. Have the partner trace the highest-risk behavior and challenge one assumption introduced by the fix. Address confirmed issues in scope and recheck material fixes together. A supported conclusion that no change is needed is valid.

Report the outcome, decisions pairing changed, verification and remaining risks. Keep the discussion internal unless requested. A partner who helped design the change cannot satisfy a required fresh review.

## If the host limits collaboration

If live messaging is unavailable, use sequential questions and replies with the same partner. If only one exchange is possible, use it for the highest-risk decision. Disclose limits on participation or visibility. Never simulate a partner, claim continuous observation or quietly replace an unavailable agent. Continue alone only when the user allows it.
