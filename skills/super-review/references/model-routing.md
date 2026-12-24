# Which agents to run, and on which models

## How many reviewer agents

Honor an explicit profile request. Otherwise choose the highest applicable profile from the full PR diff at the recorded commit, its callers and the consequences of failure. A plan label, file count or line count alone cannot establish risk. Respect project requirements and the user's cost and model limits. If they conflict, report the gap before dispatch.

| Profile | When to use it automatically | Reviewer agents |
| --- | --- | --- |
| Economy | Local, well-understood, reversible change with limited impact, such as adjusting an existing selected state | Related angles share an agent, up to five agents in all |
| Balanced | Interacting components, shared contracts, multiple failure paths or unresolved uncertainty about impact, such as a change to how several clients handle retries | One agent per applicable angle |
| Maximum | A credible failure could cause severe harm, such as cross-tenant access, irreversible data loss, incorrect charges or uncontrolled outbound messages | One agent per applicable angle, with stronger models or more effort for most of them |

Keep all applicable checks at every depth. If new evidence or a fix raises the risk, increase automatic depth for the affected checks before clearing them. Retain completed unrelated work and the existing round limit. Record the profile and the concrete reason for the choice or change. The high-risk verifier rule below applies even with a manual profile.

In Economy, the agents are:

1. correctness and testing
2. architecture, code quality, documentation, and the code's history
3. UI and accessibility, and performance and reliability
4. security
5. the overall approach

The overall approach always has its own agent in every profile, because reading the other angles' files would pull its attention from the whole to the details.

Don't start an agent if every angle it would cover is being skipped. When angles share an agent, use the strongest model and the most effort that any of them needs. If the user or the project wants a particular model for one angle, give that angle its own agent.

## The other agents

The verifier, the judge, and the agent that checks the fixes each run as their own new agent in every profile. None of them can be an agent that already did another job in this review.

Use the `high_risk_verifier` settings for the verifier when any of the problems involves sign-in or permissions, payments, secrets or private data, losing data, changes that can't be undone, things happening at the same time, or a public API.

## Choosing the model

[reviewer-requirements.yml](reviewer-requirements.yml) says how capable a model each job needs and how much effort it should use. [reviewer-models.yml](reviewer-models.yml) says which model that is for each provider. Use the provider the user asks for, or the one you're running on if they don't say.

When these disagree, the one higher on the list wins:

1. what the user asked for, including any limit on cost
2. the project's `docs/code-review/reviewers.yml`
3. the two files above

`blocked_models` and `reasoning_effort_ceiling` in reviewer-models.yml are limits the user has set. They apply to every job and every profile, and a project's settings can't override them.

If the right model isn't available, use another one the files list at the same level or higher, and say so in the PR comment. Never use a weaker one, or replace a model the user asked for, without asking. If nothing suitable is available, that job hasn't been done: say which one in the PR comment, and don't report the PR as ready to merge.
