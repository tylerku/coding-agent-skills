# Plan Review Dimensions

These nine dimensions and their bullets are a **non-exhaustive floor, not a closed checklist**. They name the bug classes that most often escape plan review. Reason from first principles about the specific system and change: any real risk you can support with evidence is in scope even when no bullet below names it, and it receives the same rigor and severity as a listed one.

Cite code evidence (`path:line`) for every claim about current behavior. Name the plan section each finding concerns.

## 1. Architecture and codebase fit

- Respects the repository's documented layer boundaries, module ownership, and naming and domain conventions (for example those in `AGENTS.md` or architecture docs).
- Avoids duplicate sources of truth, leaky abstractions, circular or cross-boundary imports, and parallel implementations of existing capabilities.
- Reuses existing services, helpers, and patterns where they fit; identifies a simpler alternative when the plan over-engineers.
- New dependencies, services, or infrastructure are justified against what the repository already provides.

## 2. Data model and migrations

- Schema changes, constraints, indexes, foreign keys, defaults, and triggers are sound for real data, and are reversible or explicitly flagged as irreversible for owner review.
- Backfills are idempotent, bounded, resumable, and safe at production row counts and lock behavior.
- Rollout order is explicit where needed for zero-downtime deploys (expand, backfill, then contract), including compatibility between old and new application versions running at once.
- Row-level or tenant-scoped access rules cover every new table and column.

## 3. Scale and performance

- Hot paths, N+1 queries, unbounded lists or scans, pagination, missing indexes, and connection-pool pressure.
- External API latency, rate limits, and timeouts, and platform limits such as serverless or function execution time.
- Heavy or third-party work stays off synchronous request and webhook paths where appropriate, with queues or background jobs that have defined concurrency and backpressure.
- Cost growth with usage (provider calls, storage, compute) is proportionate.

## 4. Correctness, concurrency, and idempotency

- Races, retries, duplicate or out-of-order webhook delivery, partial failures, crash recovery, and stale client or cache state.
- Transaction boundaries, locking or deduplication keys, unique constraints, and state-machine invariants, including every transition the plan adds or changes.
- Time zones, clocks, ordering, rounding, and money or quantity arithmetic where relevant.
- Behavior when dependencies are slow, unavailable, inconsistent, or return malformed data.

## 5. Security and isolation

- Tenant or organization isolation on every read and write, with no cross-tenant access by guessed or reused identifiers.
- Authentication and authorization checks at the correct layer, webhook signature verification, input validation, and output encoding.
- Secret handling, least-privilege credentials, and no secrets or sensitive data in client payloads, URLs, logs, or analytics.
- Compliance obligations the change triggers (for example consent, opt-out, retention, or regulated communications) are identified with an owner.

## 6. Observability and failure visibility

Apply the full standard in [observability.md](observability.md). At minimum the plan must state how every failure path is logged and reported, how unattended work reports progress and counts, which metrics, alerts, or slow-operation thresholds protect critical paths, and how sensitive data is kept out of telemetry. A plan that leaves a reachable failure path silent, or would log sensitive data, has a blocker.

## 7. Completeness and caller tracing

- Every caller, writer, background job, webhook, cache key, and downstream consumer affected by the change is identified, verified by searching the code rather than trusting the plan's list.
- External provider configuration, environment variables, webhooks, billing, feature flags, and other deployment prerequisites are listed up front with owners.
- Removal or renaming plans account for every remaining reference, including configuration and data.

## 8. User-experience gaps created by engineering choices

- Loading, empty, error, permission-denied, retry, offline, and degraded states implied by the architecture are surfaced for the product or UX owner.
- Latency, eventual consistency, notification timing, and error messages that users will observe are stated explicitly rather than left implicit.

## 9. Testing, rollout, and milestone slicing

- The unit, integration, and runtime test plan covers happy paths, unauthorized and forbidden paths, and the failure modes identified above.
- Rollout is safe: feature flags or staged exposure where warranted, a rollback path, and data repair for partially applied changes.
- Large features are sliced into independently reviewable, mergeable, and deployable increments, each leaving the system consistent.
