# Claude Code Adapter

Invoke this skill as `/plan-super-review` in Claude Code. The review contract, dimensions, observability standard, verdicts, and output contract remain unchanged.

The invocation itself must be the independent reviewer. Run it in a fresh Claude Code task or other context that did not author the plan. Do not launch subagents from inside the review, and do not use edit, write, or other mutating tools; the review is read-only.

Use Claude Code's read, search, and shell tools for repository evidence. When the caller specifies a model and effort, use them. Otherwise resolve the `frontier` capability tier for Anthropic through [reviewer-models.yml](reviewer-models.yml), applying its `blocked_models` and `reasoning_effort_ceiling` before selection. Treat a model-substitution warning as a routing event: accept the actual model only when it maps to the same or a higher capability tier and is not blocked; otherwise return `BLOCKED`. Record the requested and actual model and effort in the reviewer receipt.

`agents/openai.yaml` is ignored by Claude Code. It may remain beside the portable skill without affecting discovery or execution.
