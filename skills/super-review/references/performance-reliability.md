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

A failure nobody can see can go on for weeks. For the new or changed code, ask whether someone would find out when it fails, and whether they'd have enough to work out why. The points below describe what good looks like.

- **No silent failures that matter.** When an error, retry, dropped webhook, skipped record, or partly finished job affects someone, it's logged through the project's shared logger. Flag empty `catch` blocks, swallowed or unhandled promise rejections, fire-and-forget calls without an error handler, and any `catch` that returns a default, `null`, or an empty collection without logging why.
- **Actionable structured context.** Each failure log uses a stable event name, an intentional level, and enough context to act without reproducing the issue: tenant or organization ID (for example `orgId`), affected record IDs, provider, operation, attempt number, and the error with its stack and cause preserved. Free-form string concatenation that drops the error object or its cause is a finding.
- **Intentional levels.** `error` means a human needs to act, `warn` means degraded but recovered, and `info` means a meaningful state change. Flag expected outcomes logged as `error`, real failures downgraded to `info` or `debug`, and noisy per-iteration logging in hot loops.
- **One error-tracker report per failure.** Unexpected errors reach the project's error tracker (for example Sentry) once, at the layer that handles them, with the same context as the log. Flag missing reports for unexpected failures and duplicate capture at every layer of the same call chain.
- **Lifecycle and counts for unattended work.** Background jobs, webhooks, crons, queue consumers, migrations, and backfills log start and finish with outcome counts such as `processed`, `skipped`, and `failed`, so a partial or stalled run is distinguishable from a successful one.
- **Metrics, alerts, and slow-operation thresholds.** Critical paths expose the counters, alerts, or health signals the project already uses for comparable behavior. Flag a missing failure counter or alert on a critical path, and a missing latency warning or slow-operation threshold where an operation can approach an external provider or platform timeout (for example request, function, or webhook deadlines).
- **No sensitive data in telemetry.** Logs, traces, metrics labels, and error-tracker payloads never contain secrets, tokens, authorization headers, cookies, message bodies, or full phone numbers or email addresses. Use the project's redaction helpers, or record a redacted or hashed identifier instead.

How much this matters depends on what's failing. A payment, a lost message, or a background job that stops has to be visible to someone. A harmless fallback may not need a log at all, and logging everything hides the failures that matter. Say what would go unnoticed and who would be affected. Sensitive data in a log is always a problem.

Follow an error from where it starts to where it's handled instead of only searching for `catch`.
