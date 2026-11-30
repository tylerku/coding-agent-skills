# Performance and reliability

Review whether the change remains efficient and dependable under realistic load and failure.

## Examine

- Algorithmic complexity, repeated work, unbounded iteration, and growth with realistic input sizes.
- Database query count, N+1 behavior, indexes, query shape, pagination, transaction duration, locks, and contention.
- Network waterfalls, payload size, batching, caching, invalidation, compression, and duplicated requests.
- Client rendering frequency, expensive computations, bundle impact, images, layout work, and memory retention.
- Resource cleanup for timers, listeners, subscriptions, streams, handles, connections, and temporary files.
- Timeouts, retries, exponential backoff, jitter, circuit breaking, fallbacks, and prevention of retry storms.
- Idempotency, duplicate delivery, crash recovery, job leasing, at-least-once processing, and partial failure.
- Queues, concurrency limits, rate limits, backpressure, capacity, and graceful degradation.
- Logs, metrics, traces, health signals, and actionable failure context for new operational behavior; apply the full standard in [Observability and failure visibility](#observability-and-failure-visibility).
- Behavior when dependencies are slow, unavailable, inconsistent, or return malformed data.

## Observability and failure visibility

A failure that nobody can see is a defect even when the happy path works. Treat every new or changed operational path as owing evidence that its failures are observable, attributable, and safe to log.

- **No silent failure paths.** Every caught error, retry, fallback, dropped or ignored webhook, skipped record, and partial-work outcome writes a structured log through the project's shared logger. Flag empty `catch` blocks, swallowed or unhandled promise rejections, fire-and-forget calls without an error handler, and any `catch` that returns a default, `null`, or an empty collection without logging why.
- **Actionable structured context.** Each failure log uses a stable event name, an intentional level, and enough context to act without reproducing the issue: tenant or organization ID (for example `orgId`), affected record IDs, provider, operation, attempt number, and the error with its stack and cause preserved. Free-form string concatenation that drops the error object or its cause is a finding.
- **Intentional levels.** `error` means a human needs to act, `warn` means degraded but recovered, and `info` means a meaningful state change. Flag expected outcomes logged as `error`, real failures downgraded to `info` or `debug`, and noisy per-iteration logging in hot loops.
- **One error-tracker report per failure.** Unexpected errors reach the project's error tracker (for example Sentry) once, at the layer that handles them, with the same context as the log. Flag missing reports for unexpected failures and duplicate capture at every layer of the same call chain.
- **Lifecycle and counts for unattended work.** Background jobs, webhooks, crons, queue consumers, migrations, and backfills log start and finish with outcome counts such as `processed`, `skipped`, and `failed`, so a partial or stalled run is distinguishable from a successful one.
- **Metrics, alerts, and slow-operation thresholds.** Critical paths expose the counters, alerts, or health signals the project already uses for comparable behavior. Flag a missing failure counter or alert on a critical path, and a missing latency warning or slow-operation threshold where an operation can approach an external provider or platform timeout (for example request, function, or webhook deadlines).
- **No sensitive data in telemetry.** Logs, traces, metrics labels, and error-tracker payloads never contain secrets, tokens, authorization headers, cookies, message bodies, or full phone numbers or email addresses. Use the project's redaction helpers, or record a redacted or hashed identifier instead.

Severity guidance:

- `blocker`: a reachable failure path with no log or error-tracker signal (a silent failure), or sensitive data written to a log, trace, metric, or error-tracker payload.
- `warning`: missing context, a wrong level, duplicate reporting, missing lifecycle counts, or a missing metric, alert, or slow-operation threshold that would materially slow diagnosis or detection of a real failure.
- `improvement`: event-name consistency, log noise, or context polish with no material diagnostic impact.

Cite the exact failure path and the logging or reporting call that is missing or unsafe. Prefer tracing the error from its origin to its handling layer over pattern-matching on `catch` keywords.

## Evidence standard

Prefer measurements, query plans, profiles, benchmarks, or load-aware tests. If measurement is unavailable, a finding must still identify a concrete hot path, realistic scale, and plausible cost or failure mechanism. Avoid unsupported claims that something is merely "slow" or "not scalable."
