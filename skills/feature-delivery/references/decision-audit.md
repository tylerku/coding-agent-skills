# Pilot decision audit

Use one lightweight log per feature. This is evidence for a human review, separate from company policy and advisor memory. Keep the full audit, dissent and proposed process improvements on the private feature card when authorized. Otherwise retain them in the private handoff. For an authorized PR description update, include only a short shareable summary and unresolved concerns safe for that audience. Never publish private context.

## Capture during delivery

Would a reasonable alternative materially change the result? Record choices affecting users, business outcomes, architecture or maintenance, risk or reversibility, and assumptions that resolved a meaningful ambiguity. Include substantive disagreements and material departures from the plan even if resolved. Skip routine local details and restatements of explicit requirements. Recording a choice cannot authorize crossing a boundary.

Use a stable ID per choice. Capture the choice and owner, a short reason, credible alternative and trade-off, assumptions or dissent, and a pointer to evidence. Distinguish proposals from actual choices. Mark unknown rationale for the implementer to clarify. Never invent a justification. Record an explicit empty log if nothing qualified.

For a material departure, include the new evidence, affected VP consultations, disposition and changes to acceptance checks. The independent reviewer checks whether the appropriate consultation happened before the change and whether the result still meets the agreed outcome. Flag missing consultation for reconciliation. A justified change of method alone is no defect.

## Check for scope creep

Give the independent auditor the original request alongside the agreed scope. Before seeing the log, compare delivered behavior with both. Identify additions and apply the [three scope questions](../SKILL.md#define-scope-and-success) individually and together. Distinguish explicit owner changes, required safeguards and routine implementation choices from discretionary additions.

Then compare findings with the log. Flag unrecorded additions, unsupported assumptions and deferred ideas that slipped into the build. Have Product and Engineering resolve unauthorized scope and verify the resulting change. Correct a missing explanation for an otherwise justified addition without reopening unrelated work.

## Independent review before merge

1. Identify the feature, original request, current approved scope, relevant design or test evidence, base and exact candidate revision. Inspect the complete change against that base. An incomplete diff, missing log or unknown revision keeps the audit pending. Collect useful preliminary findings anyway.
2. Use a fresh read-only reviewer who did not plan, implement or author the log. When permitted, delegate with a clean context. Give the reviewer the scope, applicable constraints, revision and implementation evidence first. Withhold the log and prior opinions. Ask them to independently list consequential choices, supporting evidence and possible impact, including assumptions or departures. A supplied independent report can satisfy this step only with clear provenance, equivalent coverage and matching revision.
3. After the independent inventory, have that reviewer compare it with the log. Check omissions, inaccurate descriptions, weak assumptions and decisions outside delegated authority. Ask for evidence and a consequence for each finding. Preserve the original inventory and first-pass result. A second pass by the author or a simulated role cannot satisfy independence. If an independent comparison is unavailable, report **Pending** with the missing step.
4. The coordinator routes discrepancies to the implementer and affected decision owners before the walkthrough. Correct the record for logging gaps. For implementation fixes, refresh code review, QA and Product acceptance on the new candidate. Have the auditor verify corrections and report remaining concerns directly to the owner, including disagreements with leadership.

## Walkthrough and outcome

During the pilot, show the owner **every consequential decision** from the reconciled inventory, including choices the auditor supports, omissions found during review and issues the team resolved. This lets the owner judge the auditor's conclusions as well as the team's decisions. Keep this coverage until the owner explicitly chooses a narrower review.

Start in chat with the count, open concerns and links to the PR and private audit when available. Walk through one choice at a time, highest impact first. Briefly explain the decision, the implementer's reasoning or any gap, the trade-off and the auditor's assessment. Keep the original concern and resolution visible when a choice changed. If no choices qualified, report the verified empty result.

Invite the owner to accept, correct or challenge each choice. Allow explicit bulk acceptance of a visible list. Check every decision ID is accounted for before closing the audit. Never infer acceptance from silence. If the owner disagrees, distinguish missing context, poor judgment, unclear authority and a missing check. Propose only the smallest warranted improvement.

- **Pending** while evidence, independent review, corrections or explicit owner acceptance of the audited result are missing. A missing log differs from a verified empty log.
- **Changes required** for an unresolved material defect, inaccurate or omitted decision, or owner objection. Name the next action and responsible role.
- **Audit complete** only for the reviewed revision and log after independent reconciliation and explicit owner acceptance. This does not grant merge approval or replace code review, tests or other required checks. The auditor never merges. In a full delivery, return the result to the coordinator for [final merge approval](../SKILL.md#final-merge-approval).

Before recommending merge, confirm QA passed and [Product accepted](../SKILL.md#final-product-review) the current candidate, including backend-only changes. Product may rely on QA evidence without a separate hands-on session. For UI changes, check the [design handoff](claude-design.md#product-review-and-handoff) or agreed existing pattern against Product's review of the actual candidate. For a new or revised prototype, confirm the UX/UI Designer verified the saved version Product approved. Missing or mismatched evidence leaves merge readiness pending. Flag material departures. Do not dispatch edits during an audit.

Before recommending merge, apply the [legal risk check](../SKILL.md#legal-risk-check) to the actual behavior and copy. Compare relevant changes with the recorded assessment and verify fixes or exclusions against the current candidate. Reuse matching evidence. Flag missed risks even if the log is empty. Report an open hold or pending Legal review separately from the audit verdict. Owner acceptance of the audit cannot close either one.

Before reporting completion, confirm the reviewed base, candidate and log still match. On change, require independent review of the delta against the verified baseline, or repeat the review if equivalence cannot be established. Carry forward unaffected choices and revisit changed decisions with the owner. If a gate cannot be verified, keep it pending.

Report the revision, verdict, unresolved items and next action. Track original coverage as accurately logged material choices divided by all material choices found after reconciliation. Track first-pass agreement as choices the owner accepted without correction divided by choices assessed. Keep unassessed counts visible and report N/A for empty denominators. These measures inform the pilot and never substitute for approval.
