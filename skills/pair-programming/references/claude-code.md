# Claude Code

Invoke `/pair-programming` with the requested outcome and any constraints. For example, try `/pair-programming Fix duplicate notifications after a job retry and add regression coverage.`

Keep the main conversation as the writer. Use the Agent tool for a single read-only partner when available and permitted. Give it the brief in [the shared workflow](../SKILL.md). Prefer a fresh context and restrict the partner to inspection. Provide the same working tree or an accurate snapshot of the relevant changes, including untracked files. If the partner cannot see local edits, send the relevant diff directly.

Continue with the original partner when the host supports it. If you cannot resume that partner, follow the limited pairing guidance in the shared workflow. No custom agent installation is required.
