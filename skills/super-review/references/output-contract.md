# Specialist Output Contract

Return one structured report per assigned dimension with these fields. A grouped reviewer returns a `reports` array of these objects, plus separate helper evidence when assigned; never substitute one group-level pass for the dimension results:

```json
{
  "dimension": "architecture",
  "status": "pass",
  "reviewer": {
    "role": "architecture",
    "invocation": "initial:architecture",
    "runner": "codex",
    "provider": "openai",
    "model": "gpt-6.2-sol",
    "capability_tier": "frontier",
    "reasoning_effort": "high",
    "native_reasoning_effort": "high",
    "fallback": null
  },
  "rubric_sources": ["global:references/architecture.md"],
  "scope_examined": ["src/example.ts"],
  "evidence": [
    {
      "kind": "code|test|command|runtime|documentation|history",
      "source": "path, command, or observation",
      "result": "concise observed result"
    }
  ],
  "findings": [],
  "unknowns": []
}
```

The `architecture` report also carries an `implementation_inventory`, required whenever the dimension applies (see [single-implementation.md](single-implementation.md)):

```json
"implementation_inventory": [
  {
    "operation": "decide whether an order can ship",
    "kind": "decides|reads_external_state|writes_shared_state|derives_value",
    "swept": true,
    "not_swept_reason": "null, or why the operation cap left it out",
    "search_handles": ["can ship", "writes to Order.status", "carrier.createShipment"],
    "implementations": [
      { "path": "src/orders/ship.ts", "line": 88, "rule": "ships when paid and in stock", "changed_by_pr": true }
    ],
    "agree": true,
    "finding_ids": []
  }
]
```

Dimension identifiers are `correctness`, `security`, `testing`, `architecture`, `code_quality`, `documentation`, `ui_accessibility`, and `performance_reliability`.

`reviewer.role` identifies the dimension role; `reviewer.invocation` identifies the actual agent invocation, such as `initial:structure` or `verification:structure`. Reports from one grouped invocation share that identifier and actual routing receipt. Historical-context and mechanical-prepass helper evidence includes the helper role, invocation, routing, sources, candidate findings, and limitations, without adding a quality-matrix dimension. Do not imply one invocation supplied multiple independent reviewers.

`status` must be one of:

- `pass`: examined with sufficient evidence and no findings.
- `findings`: one or more findings are present.
- `not_applicable`: the dimension does not apply, with a reason in `evidence`.
- `owed`: applicable evidence could not be collected in the current environment.
- `blocked`: the review cannot make a responsible judgment without a missing decision, contract, or required access.

Each finding contains:

```json
{
  "id": "ARCH-1",
  "title": "Short concrete title",
  "severity": "blocker|warning|improvement",
  "confidence": 0.0,
  "location": { "path": "src/example.ts", "line": 42 },
  "basis": "specific rubric rule or acceptance criterion",
  "proof": "why the issue is real and reachable",
  "impact": "observable consequence",
  "remediation": "smallest appropriate fix or decision",
  "scope": "in_scope|follow_up|escalate"
}
```

Specialists propose findings only. They do not decide whether the orchestrator may edit the PR. After adjudication, attach this lifecycle record to every accepted blocker and warning:

```json
{
  "finding_id": "ARCH-1",
  "first_seen_sha": "full initial SHA",
  "root_cause_id": "RC-1 or null when independent",
  "repair_disposition": "auto_fix|decision_required|repair_owed|skip",
  "resolution_state": "fixed|open|decision_required|repair_owed|skipped",
  "disposition_reason": "why repair is safe, requires a decision, or is operationally owed",
  "repair_round": "1, 2, 3, or null",
  "repair_commit": "full SHA of the round's repair commit or null",
  "repair_summary": "what changed or why no edit was made",
  "verification": ["command, specialist conclusion, or other exact evidence"]
}
```

Do not use `fixed` until the repair is pushed and verified on the PR's final SHA. Preserve the original finding ID and first-seen SHA even when the original line no longer exists.

Use `blocker` only when the current change cannot safely land. Use `warning` for a real, material quality problem that may be consciously accepted. Use `improvement` for worthwhile non-blocking refinement. Do not encode importance in confidence. For mandatory project layer rules, apply the classification requirements in [architecture.md](architecture.md#project-boundary-conformance): a verified in-scope violation is at least `warning`, unless an explicit applicable exception or superseding instruction establishes conformance. Repair cost or approval needs do not make the violation an optional improvement.

## Principal engineer report

The `principal_engineer` advisory lane returns one report in this shape instead of a dimension report. Follow [principal-engineer.md](principal-engineer.md) for the verdict and weight rules:

```json
{
  "lane": "principal_engineer",
  "status": "completed|not_applicable|owed",
  "verdict": "endorse|endorse_with_suggestions|reconsider_approach",
  "reviewer": { "role": "principal_engineer", "invocation": "initial:principal" },
  "problem_statement": "the problem in one or two sentences, independent of the chosen solution",
  "independent_sketch": "how you would have approached it in this codebase, in a few sentences",
  "strengths": ["what the change gets right and should keep"],
  "recommendations": [
    {
      "id": "PE-1",
      "title": "Short concrete title",
      "weight": "material|suggestion|raise_with_owner",
      "theme": "problem_fit|simplicity|reuse|placement|data_api_design|failure_design|operability|evolvability|scope_sequencing|testability",
      "confidence": 0.0,
      "location": { "path": "src/example.ts", "line": 42 },
      "current": "what the change does now",
      "alternative": "what to do instead, concretely enough to act on",
      "basis": "existing code, pattern, rule, or contract supporting the alternative",
      "tradeoff": "what the alternative costs and saves, and when the difference matters",
      "reversibility": "one_way|two_way",
      "suggested_dimension": "architecture"
    }
  ],
  "incidental_observations": [],
  "unknowns": []
}
```

`reviewer` carries the same routing fields as a dimension report. Rank recommendations by value and return at most five. `confidence` uses the anchors below and measures whether the factual basis is correct, not how much better the alternative is. `suggested_dimension` uses a dimension identifier. `incidental_observations` holds possible defects outside this lane for the orchestrator to route to the responsible dimension; they are not findings until a specialist or the adjudicator establishes them.

## Root-cause report

The `root_cause_analysis` reviewer returns one report in this shape. Follow [root-cause.md](root-cause.md) for when it runs and how clusters are formed:

```json
{
  "lane": "root_cause_analysis",
  "status": "completed|not_required|owed",
  "reviewer": { "role": "root_cause_analysis", "invocation": "initial:root_cause" },
  "trigger": "initial|post_repair_finding|builder_disagreement",
  "judgment": {
    "verdict": "proceed|replace|escalate|stop",
    "reasoning": "evidence and judgment",
    "skip": [{ "finding_id": "CORR-3", "reason": "why it is not worth fixing" }],
    "fix_before_merge": ["finding IDs that have to be fixed before merge"],
    "design_changed": false
  },
  "root_causes": [
    {
      "id": "RC-1",
      "title": "Short name for the design property",
      "cause": "the structural property that allowed every member, in one or two sentences",
      "mechanism_evidence": [{ "path": "src/example.tsx", "line": 42, "shows": "what this code shows about the shared mechanism" }],
      "members": [{ "finding_id": "CORR-2", "how_cause_produced_it": "one sentence" }],
      "latent_members": ["defects the same cause would produce that no reviewer reported"],
      "recurrence": "earlier rounds, runs, or commits that patched this area, or null",
      "hotspot_audit": "moving parts coordinating this concern now, and which exist only to patch earlier findings",
      "target_design": "single owner, single path, enforcement point, and what gets deleted",
      "resolution_by_member": [{ "finding_id": "CORR-2", "resolved_by": "construction|targeted_change", "note": "how" }],
      "scope": "pr_code|crosses_pre_existing_code",
      "expected_change": "files and rough diff size; whether it should shrink the code",
      "tests_to_keep": ["existing tests that pin behavior the fix must preserve"],
      "tests_to_add": ["tests that fail without the fix, including for latent members"],
      "decisions_needed": [{ "question": "exact owner question", "options": ["option and what it resolves"] }],
      "confidence": 0.0
    }
  ],
  "independent": ["finding IDs with no shared cause"],
  "unknowns": []
}
```

`confidence` uses the anchors below and measures whether the shared mechanism is established, not how much better the target design is. A root cause with confidence below `0.75` is reported but its members are repaired as `independent` findings unless the orchestrator verifies the mechanism itself.

## Repair check report

The `repair_check` reviewer returns `{ "lane": "repair_check", "status": "completed|owed", "reviewer": {...}, "head": "full SHA checked", "planned": [{ "id": "RC-1", "fixed": true, "evidence": "what shows it" }], "findings": [], "unknowns": [] }`. `findings` uses the finding shape above for anything the fixes broke.

## Confidence anchors

`confidence` estimates whether the finding's factual claim is correct. It does not measure severity, impact, or how strongly the reviewer feels.

- `0.00`: disproven or unsupported; reject it.
- `0.25`: plausible hypothesis with no verified mechanism or reachability.
- `0.50`: mechanism is supported, but reachability, conditions, or impact remain materially uncertain.
- `0.75`: reachable and likely, supported by code and relevant context, but not directly demonstrated.
- `0.90`: strongly established by deterministic evidence, a focused test, or a fully traced unavoidable code path.
- `1.00`: reproduced directly or logically unavoidable under confirmed conditions.

Use intermediate values only when the evidence genuinely falls between anchors. Do not discard a severe low-confidence concern solely because of its score; route it to adjudication or record it as unresolved uncertainty.

Findings must cite changed code or a directly affected contract. Avoid style preferences without a rubric basis, speculative scale concerns without a plausible mechanism, and recommendations whose complexity exceeds their benefit.

## Final matrix status

Specialist statuses describe their raw report. After consolidated adjudication and evidence reconciliation, recompute the final dimension status using this precedence:

1. `blocked` when a missing decision, target, effective rubric, or required access prevents a responsible conclusion.
2. `owed` when the dimension is applicable but required evidence could not be collected.
3. `decision_required` when an accepted finding cannot be resolved without a human decision.
4. `findings` when another accepted finding remains unresolved.
5. `pass_after_fixes` when accepted findings were verified fixed on the final SHA and none remain unresolved.
6. `pass` when evidence is sufficient and no accepted finding was established.
7. `not_applicable` only when the dimension truly does not apply.

A higher-precedence status does not hide accepted findings; list them alongside the status. If all proposed findings are rejected and no evidence debt remains, report `pass`. Fixed findings remain in the lifecycle report but do not make the final lane `findings`.

`unknowns` records limitations outside the source-review contract, including missing runtime or screenshot evidence. Their presence does not automatically make a source-review lane `owed`; use `owed` only when evidence required to judge the source change itself could not be collected.
