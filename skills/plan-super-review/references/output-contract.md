# Plan Review Output Contract

Return one human-readable report followed by one machine-readable JSON object with the same content.

## Human-readable report

1. **Verdict:** `APPROVE`, `CHANGES_REQUIRED`, `BLOCKED`, or `STALE`.
2. **Summary:** two to four sentences on overall readiness and the single biggest risk.
3. **Findings** grouped by severity (`blocker`, then `warning`, then `improvement`). Each finding includes:
   - **ID and title**, for example `PLAN-1: Call lookup omits the organization filter`.
   - **Plan section** the finding concerns.
   - **Code evidence** as `path:line` references at the frozen base SHA.
   - **Why it matters:** the concrete failure mode.
   - **Recommended change** to the plan, specific enough to apply.
4. **Dimension matrix:** each of the nine dimensions with `pass`, `findings`, `not_applicable` (with reason), or `blocked`, plus any first-principles risk area reviewed beyond them.
5. **Author choices challenged:** each unapproved choice and whether it is necessary.
6. **Open questions:** anything that cannot be verified from the repository (for example production data shape or provider settings), each with its owner (`engineering`, `product`, `compliance`, or `owner`).

## Machine-readable result

```json
{
  "verdict": "APPROVE|CHANGES_REQUIRED|BLOCKED|STALE",
  "target": {
    "plan_source": "path, URL, or tracker card",
    "plan_revision": "content hash, revision ID, or last-edited timestamp",
    "repository": "owner/name",
    "base_ref": "branch name",
    "base_sha": "full commit SHA"
  },
  "reviewer": {
    "runner": "caller-specified runner",
    "provider": "caller-specified provider",
    "model": "actual model identifier",
    "capability_tier": "frontier",
    "requested_reasoning_effort": "high",
    "effective_reasoning_effort": "high",
    "fallback": null
  },
  "rubric_sources": ["global:references/review-dimensions.md", "global:references/observability.md"],
  "dimensions": [
    { "dimension": "architecture", "status": "pass|findings|not_applicable|blocked", "evidence": [] }
  ],
  "findings": [
    {
      "id": "PLAN-1",
      "title": "Short concrete title",
      "severity": "blocker|warning|improvement",
      "confidence": 0.0,
      "dimension": "security",
      "plan_section": "section heading or anchor",
      "evidence": [{ "path": "src/example.ts", "line": 42 }],
      "impact": "concrete failure mode",
      "recommendation": "specific change to the plan",
      "scope": "in_scope|follow_up|escalate"
    }
  ],
  "author_choices": [{ "choice": "description", "assessment": "necessary|simplify|remove" }],
  "open_questions": [{ "question": "description", "owner": "engineering|product|compliance|owner" }]
}
```

Dimension identifiers are `architecture`, `data_model`, `scale_performance`, `correctness`, `security`, `observability`, `completeness`, `ux_gaps`, and `testing_rollout`. Risks found beyond these use the closest identifier and say so in the title.

A verdict of `APPROVE` with any `blocker` finding is invalid. Never report a finding as resolved; resolution happens only through a revised plan and a fresh review.
