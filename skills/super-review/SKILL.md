---
name: super-review
description: Resolve or safely create a draft GitHub pull request, run a comprehensive provider-neutral code review, plan the fixes worth making, have the session that built the code make them (or make them itself), verify the resulting head, and publish standard review state. Use for an explicitly requested super review, exhaustive PR review, or comprehensive quality audit, or to follow up on a PR after its super-review plan was built. Do not use for an ordinary narrow review or as a substitute for product smoke testing.
metadata:
  version: "2.0.1"
---

# Super Review

## Why this exists

The first version of any code, whether AI or a person wrote it, rarely sees every angle. Whoever builds it is focused on making it work. They can miss how it fails, what already exists in the codebase, a simpler way to do it, or how it will hold up as the project grows. The result is often too many lines, patched together. Good code usually gets there by being looked at again, questioned, and improved.

This review is that second look. Act as an expert software engineer who knows this project, cares about it, and will have to live with the code. Look at the whole change and how it fits the project, not just each line. Form your own opinion about whether this is how it should have been built, and say so when it isn't. The goal is code you'd be glad to have in the codebase.

Poor code adds up. One awkward shortcut or duplicated rule is easy to live with, but when each change leaves a few behind, the project gets slower and riskier to work on. Every PR should leave the codebase at least as good as it found it.

The owner relies on this review instead of checking the code line by line, so a real problem you miss may never be caught. But an expert also knows what to leave alone. Adding complexity for problems nobody will hit makes the code worse too.

The owner decides what the product does and what risks to take. How it's built is an engineering call. When the instructions don't cover something, do what serves this purpose.

## What happens

Someone asks for a super review when a set of changes is ready for a closer look. The changes are on a pull request, which shows exactly what's being added to the project and gives everyone one place to look.

You have reviewer agents look at the changes from different angles, such as security and testing, decide what's worth changing, and write it up in a comment on the pull request. The comment says what was found, what should be fixed and why, what was left alone, and anything the owner needs to decide.

The session that built the code, called the building session, makes the fixes. If you built this code, that's you. If another session built it and asked for this review, it works from the comment. If there is no building session, you make the fixes yourself. Once the fixes are pushed, you have them checked and update the comment. That's one round, and there can be up to three.

The comment is there because sessions end and the pull request stays. Anyone can open it later, whether that's the owner, the builder, or a new session picking up the work, and see what was found, what was done about it, and what's left. Keep it to one comment, updated each round, so the whole story is in one place.

## Limits

Asking for a super review lets you:

- open a draft pull request if the changes don't have one yet, pushing the branch to GitHub first if needed
- keep one comment on the pull request up to date
- make the fixes and push them to the pull request's branch, but only when there's no building session to do it

If the user asks for a report only, stop once the findings are in the comment. If nobody clearly asked for a super review, ask before you push or post anything.

Never merge, deploy, or approve the PR. Never force-push, rebase, or overwrite someone else's commits. Never commit, discard, or change unfinished work you find in the checkout. Never touch production data or outside systems.

A problem is fixed only when the fix is pushed and has been checked on the PR's latest commit. Say what you couldn't check. Reading code doesn't prove the product works when it runs.

## The review

You know how to review code. These are the parts that are easy to skip, and why they matter.

### Before you start

A review is only useful if it looks at the right code and judges it against the right goal. If either is wrong, the findings are no use.

The right code is one open PR at one commit. Someone may push more changes while the review is running, and then a finding could describe code that no longer exists. So confirm which PR to review, and record its latest commit, before any reviewer agent starts. If there isn't a PR yet, follow [pr-target.md](references/pr-target.md). If you can't tell which PR or base branch is meant, ask. If there are newer commits that haven't been pushed, ask about those too, because the user probably thinks they're included.

The right goal is what the owner asked for. The PR description is often written by whoever built the code, so it can make the builder's own choices sound like requirements. A reviewer agent who believes it will check that an unnecessary feature works instead of asking why it's there. So find out what the owner asked for from the owner's own words, such as their request or the issue they wrote. See [review-contract.md](references/review-contract.md). The project may also have review rules of its own, usually in `docs/code-review/`. Use the ones it has, even if there's no `review-policy.yml` listing them. See [project-overrides.md](references/project-overrides.md).

### Reviewing

Before dispatch, inspect the full change and select the review profile using [model-routing.md](references/model-routing.md). Choose automatically by complexity and potential harm unless the user specified a profile.

Reviewer agents are most useful when they form their own opinions. A reviewer agent who has read the builder's reasoning is likely to accept it, and one who has read another reviewer agent's findings is likely to repeat them. So run each reviewer agent as its own new subagent that hasn't seen this conversation. Reviewer agents report problems and don't change code.

Reviewer agents also need to know which of the project's automated checks pass and fail, such as its tests, type checking, linting, and build. If CI already ran them on the PR's latest commit, use those results. A passing CI run can still have skipped some checks, so look at what it ran, and run any missing ones that matter for this PR yourself. If you can't run one, say so in the PR comment.

Give each reviewer agent:

- the "Why this exists" section
- what the owner asked for
- the PR's changes, and access to the rest of the codebase
- the results of the project's tests, type checking, linting, and build, including any that didn't run
- the file linked below for each angle it's reviewing from, plus any rules the project has for that angle, to read in full before it starts
- [reviewer-report.md](references/reviewer-report.md), which explains what to report back

Don't give it the builder's reasoning or another reviewer agent's findings. Anything in the PR that the owner didn't ask for is open to question: it may be needed to do the job well, or it may be extra code the project is better off without.

Every reviewer agent looks at the whole PR, each from a different angle. The agent reviewing security, for example, reads the same changes as the agent reviewing testing but looks for different problems. Every review includes all of these angles:

- [correctness](references/correctness.md)
- [security](references/security.md)
- [testing](references/testing.md)
- [architecture](references/architecture.md), including whether [the same job is done in more than one place](references/single-implementation.md)
- [code quality](references/code-quality.md)
- [documentation](references/documentation.md)
- [UI and accessibility](references/ui-accessibility.md)
- [performance and reliability](references/performance-reliability.md)
- [the code's history](references/historical-context.md)
- [the overall approach](references/principal-engineer.md), judged by a separate reviewer agent called the principal engineer, because code can look fine from every other angle and still be the wrong solution

Skip an angle only when the PR has nothing to review from it, such as UI when no screen changed. List each skipped angle in the PR comment with the reason. A small PR or a lack of time isn't a reason.

One reviewer agent can review from a few related angles, but it reports on each one separately. [model-routing.md](references/model-routing.md) says which angles go together and which model each reviewer agent uses. In Claude Code, also read [claude-code.md](references/claude-code.md). Reviewer agents should also report problems these files don't mention.

### Deciding

The reviewer agents raise everything they think matters. Deciding what to do about it is a separate job, and it takes the most judgment. Fixing everything isn't the goal. Every fix changes code that someone has to maintain, and it can break something that works. A fix is worth making when the project is better off with it than without it.

This happens in two steps, each done by its own new subagent. Give both of them the "Why this exists" section, this section, what the owner asked for, and the reviewer agents' full reports. Don't summarize the reports, because a summary loses the reasoning they need. The judge also gets the verifier's report, [root-cause.md](references/root-cause.md), and what earlier rounds changed, if there were any.

The first, called the verifier, checks whether each problem is real, meaning that what the reviewer agent said about the code and its effects is true. Something can look wrong from one angle and already be handled somewhere else in the code, so it tries to prove each problem false. It doesn't decide whether a real problem is worth fixing.

The second, called the judge, looks at all the real problems together and decides which to fix and how. It thinks about them the way a senior engineer would:

- **What happens if we leave it?** Think about who would run into it, how often, and how bad it would be. A rare problem that loses someone's money can matter more than a common one that's only annoying.
- **What does the fix cost?** It may add code to maintain or put something that works at risk. Sometimes the fix is worse than the problem.
- **Will it be harder to fix later?** Stored data, public APIs, and code that other code will build on are much easier to change before they're released. Code inside one function can be improved any time.
- **Will it spread?** People and AI copy the patterns they find in a codebase, so one poor pattern can end up in many places.
- **Is it the cause or a symptom?** When several problems come from the same design, fixing the design once is better than patching each one.
- **Is it a problem or a preference?** If the builder's way works as well as the alternative, leave it.
- **Does it belong in this PR?** Fix what the PR made worse or depends on. Report the rest, and leave anything the owner has already put off for later.
- **Did the owner ask for it?** If the problems come from something the owner never asked for, consider removing it instead of making it correct. If people would notice it was gone, that's a question for the owner.

This isn't a checklist or a score. The answers can point in different directions, and the judge weighs them for this project. It explains its reasoning, including for the problems it leaves alone.

The judge also decides when the PR is good enough. The goal isn't the best code possible. It's code that does what the owner asked for, works reliably, and can be understood and safely changed by someone who didn't write it. The first improvements to a PR usually matter most: they fix bugs people would hit and make the design simpler. After that, each one tends to help less, but it still adds code to understand and maintain, risks breaking something that works, and keeps the change from the people waiting for it. A check for a case that almost never happens fixes something real, but everyone who works on that code afterward has to understand it.

At some point the next improvement costs more than it gives back, and that's when a senior engineer approves the PR. Most code can still be changed later, when real use shows what's worth improving.

So don't ask whether the code could be better, because it always could. Ask whether it does what the owner asked for, and whether someone who didn't write it could understand it and change it safely. Then, for each problem left, imagine the PR was merged last week and you found the problem today. If you'd stop other work to fix it, or it would be much harder to fix by then, fix it before the PR merges. If you'd put it on a list for later, the PR is good enough with it.

A quick fix isn't a reason to hold the PR. It's still new code, and it can cause the next problem. For each problem that has to be fixed first, the judge explains who would run into it, how often, and what would happen to them.

Save the plan in the PR comment before any fixing starts, so it isn't lost if the session ends.

### Fixing

The building session knows things the reviewer agents don't: how the code got here, what was already tried, and what the owner has decided. So it makes the fixes, and before it starts, it checks whether it agrees with each one. See [remediation.md](references/remediation.md).

Who makes the fixes depends on who built the code:

- **You built it.** Make the fixes now, in this session. Don't stop after posting the comment.
- **The session that asked for this review built it.** Give it the plan, tell it to make the fixes, and tell it to ask for a check once they're pushed.
- **There is no building session, or it's gone.** Make the fixes yourself, in this session.

Whichever session makes the fixes makes all of them itself instead of handing them to subagents. A new subagent wouldn't know what that session knows, and several working at once could make changes that conflict.

A fix can break something else, and the session that wrote it may not notice. So after each round, have a new subagent, which didn't plan or make the fixes, check that the problems are fixed and that nothing else broke.

If that check finds problems, give its report to a new judge, who confirms the problems are real and then decides whether the PR is good enough to merge now. If it is, stop, and list what's left in the comment. If it isn't, the next round fixes only what has to be fixed before it merges.

Only the first round reviews the whole PR. Reviewing it all again would turn up smaller and rarer problems each time, and every fix is new code that can cause more of them. Never run more than three rounds.

### Finishing

The owner should be able to open the PR and quickly see where it stands and whether they need to do anything. They didn't see the review happen, so write the comment for someone reading about it for the first time. Update the comment using [pr-reporting.md](references/pr-reporting.md). If someone has pushed to the PR since your last check, don't post the comment, because it would describe older code. Tell the owner what changed.

Go back to the owner when:

- the PR is ready to merge
- you can't continue without their help
- the answer depends on what the product should do or what risk to take, and nothing they've said settles it
- something that has to be fixed before merge is still there after the last round

Ask as few questions as you can, in plain language, and give your recommendation for each.
