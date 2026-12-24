# The PR comment

The comment is how the owner, the building session, and any later session find out what happened. It has a set layout because each of them needs to find their part quickly, and because a new session has to be able to continue from it. Inside each section, explain things in whatever way is clearest.

## Keep one comment

The comment starts with the marker `<!-- super-review-report:v8 -->`. Look for an existing comment with that marker, or with an older version of it such as `v7`, posted by the account you're using. If there is one, update it. If not, create one. Never edit a comment another account posted.

Give each problem a short ID, such as P1, when it first appears, and keep that ID in every round. Keep earlier rounds and problems in the comment when you update it, so the history isn't lost.

## Layout

Use these sections in this order. Write "None" in a section that has nothing in it.

````markdown
<!-- super-review-report:v8 -->
## Super Review

**{{Ready to merge | Fixes needed | Waiting on the owner | Couldn't finish}}** · commit [`{{short_sha}}`]({{commit_url}}) · round {{n}} of up to 3 · {{date_and_time_utc}}

{{Where the PR stands, in a few sentences the owner can read on their own.}}

### Needed from the owner

{{Numbered questions. For each: the choice in plain language, what happens if nothing is done, what you recommend, and the problem IDs it settles.}}

### Plan

{{Fixes that haven't been made yet. See "The plan" below.}}

### Problems

**Fixed**
- **P1: {{title}}.** {{What went wrong and who it affected.}} {{How it was fixed, in which round, and how that was checked.}} [{{file and line}}]({{link}})

**Not fixed yet**
- **P2: {{title}}.** {{What goes wrong, who it affects, and what's needed. Say if it has to be fixed before the PR merges.}} [{{file and line}}]({{link}})

**Left alone**
- **P3: {{title}}.** {{What it is, why it isn't worth fixing or doesn't belong in this PR, and who decided.}} [{{file and line}}]({{link}})

### Rounds

| Round | What the judge decided | What changed | Commit |
| --- | --- | --- | --- |

### What the review found from each angle

| Angle | Result |
| --- | --- |
| {{angle}} | {{One or two sentences: how the PR holds up from this angle, or why the angle was skipped.}} |

### What wasn't checked

{{Checks that didn't run, things the reviewer agents couldn't confirm, and that this review reads code and doesn't test the running app.}}

<details>
<summary>Which agents did the review</summary>

**Review profile** — {{Economy, Balanced or Maximum. Give one reason, including any explicit override or increase during review.}}

| Job | Angles | Model and effort |
| --- | --- | --- |

</details>
````

"Ready to merge" means nothing that has to be fixed before merge is left, and nothing is waiting on the owner.

List all ten angles, including any that were skipped. Link to code at a specific commit, not a branch, so the link still shows the right lines later. Give a problem the reviewer agents reported but the verifier found to be wrong one short line under "Left alone", so nobody has to look into it again.

## The plan

The session making the fixes may never have seen this skill, so the plan has to make sense without it. Start the section with the two quoted paragraphs from "Question the plan first" in [remediation.md](remediation.md), word for word, then this:

> Make the fixes you agree with on this PR's branch, starting from commit `{{full_sha}}`. Make them yourself, as one piece of work, instead of handing them to subagents. Run the project's checks and push one normal commit. Then ask for a super review follow-up on this PR, and say what you skipped or did differently and why. If you disagree about something marked "fix before merge", or think something left alone has to be fixed, ask for a new judge before you build. Keep going until the review says it's finished or needs the owner. Don't merge the PR.

Then write the judge's plan, with its reasoning. For each fix, say what's wrong, what should be true when it's done, what gets deleted, what has to keep working, and how to tell that it worked. Mark the ones that have to be fixed before merge.

Once a round is built, replace its plan with anything the building session skipped or did differently, and why.

## Before you post

Check that the PR is still open and its latest commit is the one you're reporting on. If it isn't, don't post. Say what changed.

If posting fails, give the whole report in the session and say it wasn't posted.

Post only this comment. Don't add line comments, labels, or a review to the PR unless the user or the project asks for them.
