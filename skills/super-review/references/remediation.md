# Making and checking the fixes

## Question the plan first

> Before you build anything, look at this plan as the head of engineering who owns this codebase and will live with it for years. You want it to get better with every change, and you don't spend the team's time on problems that don't matter.
>
> You also have context the reviewers didn't: how the code got here, where the project is going, and what its owner has decided. Is each problem real and worth solving, and is this the best fix for it? The best fix suits the problem: sometimes a redesign, sometimes one line, sometimes nothing. Where you see it differently, say why.

You can skip a fix, or do it differently, by recording your reason in the PR comment.

The exception is a problem the judge said has to be fixed before the PR merges. To skip one of those, ask for a new judge to look at your reason before you build. Do the same if you think something the judge left alone has to be fixed. A decision the owner has already made settles it without a new judge. Say where they made it.

## Make the fixes

Work out the design before you edit, and make the round's fixes as one piece of work instead of one patch per problem. If you're cleaning up patchwork and end up with more moving parts than you started with, stop and rethink it.

A fix often goes wrong somewhere other than the line you changed. Check everything that uses the code you're changing, and look for the same mistake elsewhere in the PR. When you change a condition, check what it now lets through and what it now blocks.

Show that what worked before still works. Give each fix a test that fails without it, set up the way things really happen in the app.

Keep to the plan. If you notice something else, put it in the PR comment instead of growing the fix.

Before you push, read all your changes the way a reviewer would.

## Push them

- Start from the commit the plan was written for. If someone else has pushed since, stop and say so. Never overwrite their work.
- Keep the fixes separate from any unfinished work in the checkout. Use a separate worktree if you need to.
- Run the checks that cover what you changed. Don't push if your changes made one fail.
- Push one normal commit for the round to the PR's own branch. If the PR comes from a fork, that branch is in the contributor's repository, not a branch with the same name in the main one. Merge in the base branch only when the fixes need it. Never force-push.
- If you can't push, say what's stopping you, and list those fixes as not done.

## Check them

Start the subagent that checks the fixes once they're pushed and CI has finished on the new commit. Give it:

- the "Why this exists" section
- what the owner asked for
- the plan, and anything that was skipped or done differently and why
- the new commit, and the changes since the last one that was checked
- the CI results

It answers these questions, in its own words:

- Is each planned problem really fixed? If the plan was to remove a cause, is the cause gone, or was each problem patched?
- Did the fixes break anything that worked?
- Is the code simpler or clearer than before, or did the fixes add patchwork of their own?

This isn't a new review of the whole PR. The job is to find out whether the fixes work and are safe to merge. If they are, say so instead of looking for rarer cases.

## Pick up a review partway through

A review can continue in a new session, because the PR comment holds the plan and what has happened so far. Read it, then check that the PR's latest commit is the one the plan was written for, or that commit plus the fixes.

- If the plan hasn't been built, build it.
- If the fixes are pushed but not checked, check them.
- If the building session is asking about something it disagrees with, start a new judge.

If someone has pushed other changes, the review so far doesn't cover them. Say so.
