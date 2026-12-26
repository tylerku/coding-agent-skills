# Claude Code

Invoke `/pair-programming` with a concrete goal, such as fixing duplicate notifications after a job retry.

Keep the main conversation as the writer. Read the installed `staff-engineer` skill in that conversation. When permitted, use the Agent tool to start one resumable background partner with the [shared brief](../SKILL.md). Keep the partner read-only with messaging available. Save its agent ID.

When available, use `SendMessage` to send questions, changes and replies to that ID, including when resuming the partner. Tell the partner to use `SendMessage` addressed to `main` to initiate questions and flag concerns immediately. Check that replies refer to the current edits. Supply the actual diff and relevant new files whenever local changes are invisible to the partner.

If messaging or resuming is unavailable, follow the shared workflow's fallback. Do not launch a fresh agent for each exchange.
