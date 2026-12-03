# Finding the cause and planning the fix

This is for the judge. The "Deciding" section you were given covers how to think about whether a problem is worth fixing. This covers how to see what several problems have in common, and how to plan the fix.

## Look for what the problems share

When several problems come from one weakness in the design, fixing them one at a time adds a check, a flag, or a special case for each. Every one looks reasonable by itself. Together they become patchwork that causes the next set of problems.

So before you plan anything, ask what it was about the way this was built that let these problems happen, and keep asking until the answer is about the design instead of a missing line. Common answers are:

- one thing is handled in several places, such as the same state kept in two components, or the same rule written into several paths
- parts stay out of each other's way using flags, timers, or page-wide listeners
- every caller has to remember a rule, when one place could enforce it
- logic sits in the wrong layer, so each caller repeats part of it
- the data allows combinations that should be impossible, so everything that reads it has to check
- steps have to happen in a certain order, and nothing makes sure they do

Read the whole area the problems are in, not just the lines that were reported, and look at how often it has been fixed before. Code that keeps needing fixes usually has a design problem.

Make sure the link is real. For each problem, check that changing the cause would have prevented it. Problems in the same file can have different causes, and plenty of problems share nothing and should be handled on their own.

## Choose the fix

The best fix suits the problem. It can be one line, a redesign, or deleting code. Prefer the fix that leaves less code behind, even if a rare case stays unhandled. The code a fix adds is new, so that's often where the next problems are. List any case you leave unhandled under "Left alone" in the PR comment, so someone can come back to it.

If the whole approach is wrong, redoing it is an option, but have a strong reason. The current version may already work, and changing it can break it.

Think about what else the same cause would break that nobody reported, and cover that too.

For each fix, explain what should be true when it's done, what gets deleted, what has to keep working, and how to tell that it worked. Leave the details of the code to the session making the fix.

## When the owner has to decide

The owner decides what the product does and what risks to take. That includes anything that's hard to undo once it's released, such as changing existing data. Everything about how the code is built is yours and the building session's to settle.

Ask the owner only when the answer depends on one of those and nothing they've already said settles it. Explain the choice in plain language, what happens if nothing is done, and what you recommend. If several problems depend on the same answer, ask once. Anything that doesn't depend on the answer can go ahead.

## When this review has already led to fixes

From the second round on, you're looking at what a subagent found when it checked the fixes from the round before. No verifier has looked at these problems, so first confirm that each one is real. Then decide whether the PR is good enough to merge now.

If one of those fixes caused a problem, work out why before you decide what to do. If the fix was a good idea with a mistake in it, correct the mistake itself instead of adding a special case around it. If it was a bad idea, take it out. Redesign only when the design is what's causing the problems, because replacing code that was just rebuilt often brings new ones. The code doesn't have to end up perfect, but it should end up better than it was before this review.

When a problem comes back in a rarer form after it was fixed, don't patch it again. Decide whether the code is good enough as it is or the design needs to change.

## When the building session disagrees

You may be asked to settle a disagreement between an earlier judge and the building session. The building session may know something the judge didn't, so weigh its reason on its merits. Your decision settles it, unless the answer is the owner's to give.

## What to report back

Explain your thinking in your own words: what you'd fix and how, what you'd leave alone and why, what has to be fixed before the PR merges, and anything for the owner. Include whatever else would help the session making the fixes. It isn't a form to fill in.
