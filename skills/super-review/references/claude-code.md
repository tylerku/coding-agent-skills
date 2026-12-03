# Running in Claude Code

Start this skill with `/super-review`.

Use the `Agent` tool to run each reviewer agent, the verifier, the judge, and the agent that checks the fixes. Start a new agent for each one, not a fork, because a fork would carry over this conversation. A new agent knows only what you put in its prompt, so include everything "Reviewing" and "Deciding" say to give it. Run the reviewer agents at the same time when you can.

The skill comes with its own agents. They can read code and run commands, but can't edit files or start other agents. Choose by the capability level the job needs in [reviewer-requirements.yml](reviewer-requirements.yml):

| Level | Agent |
| --- | --- |
| `routine` | `super-review-routine-high` |
| `advanced` | `super-review-advanced-high` |
| `frontier` | `super-review-frontier-high` |

`super-review-frontier-maximum` is an older name that now does the same as `super-review-frontier-high`.

If these agents aren't installed, stop and tell the user how to install them. Don't use the general-purpose agent instead, because it can edit files.

If Claude Code says it used a different model from the one you asked for, check it against [model-routing.md](model-routing.md). Record the model that really ran in the PR comment, or say that you couldn't tell.
