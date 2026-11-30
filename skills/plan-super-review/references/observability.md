# Observability and Failure Visibility

A failure that nobody can see is a defect even when the happy path works. The plan must specify, for every new or changed operational path, how failures become observable, attributable, and safe to log. Verify the plan's claims against the project's actual logger, error tracker, metrics, and redaction helpers.

## Standard

- **No silent failure paths.** Every caught error, retry, fallback, dropped or ignored webhook, skipped record, and partial-work outcome writes a structured log through the project's shared logger. The plan must not rely on empty `catch` blocks, swallowed or unhandled promise rejections, fire-and-forget calls without an error handler, or a `catch` that returns a default, `null`, or an empty collection without logging why.
- **Actionable structured context.** Each failure log uses a stable event name, an intentional level, and enough context to act without reproducing the issue: tenant or organization ID (for example `orgId`), affected record IDs, provider, operation, attempt number, and the error with its stack and cause preserved.
- **Intentional levels.** `error` means a human needs to act, `warn` means degraded but recovered, and `info` means a meaningful state change. No noisy per-iteration logging in hot loops.
- **One error-tracker report per failure.** Unexpected errors reach the project's error tracker (for example Sentry) once, at the layer that handles them, with the same context as the log, rather than being captured again at every layer.
- **Lifecycle and counts for unattended work.** Background jobs, webhooks, crons, queue consumers, migrations, and backfills log start and finish with outcome counts such as `processed`, `skipped`, and `failed`, so a partial or stalled run is distinguishable from a successful one.
- **Metrics, alerts, and slow-operation thresholds.** Critical paths expose the counters, alerts, or health signals the project already uses for comparable behavior. Flag a missing failure counter or alert on a critical path, and a missing latency warning or slow-operation threshold where an operation can approach an external provider or platform timeout (for example request, function, or webhook deadlines).
- **No sensitive data in telemetry.** Logs, traces, metric labels, and error-tracker payloads never contain secrets, tokens, authorization headers, cookies, message bodies, or full phone numbers or email addresses. The plan uses the project's redaction helpers or records a redacted or hashed identifier instead.

## Severity

- `blocker`: the plan leaves a reachable failure path with no log or error-tracker signal (a silent failure), or would write sensitive data to a log, trace, metric, or error-tracker payload.
- `warning`: missing context, a wrong level, duplicate reporting, missing lifecycle counts, or a missing metric, alert, or slow-operation threshold that would materially slow diagnosis or detection of a real failure.
- `improvement`: event-name consistency, log noise, or context polish with no material diagnostic impact.
