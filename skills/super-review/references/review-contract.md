# What the owner asked for

Every reviewer agent compares the PR with what the owner asked for, so a mistake here makes all of them look for the wrong things.

Look in these places. When two disagree, go with the one higher on the list:

1. What the user says in this request.
2. The issue, task, or plan the owner wrote or approved.
3. The PR description, if the owner wrote it. Agents write many of them, and then it describes what was built, not what was wanted. A line such as "Generated with" is a sign of that, and so are project instructions that tell agents to write PRs.
4. The project's instructions and documentation.
5. Existing tests and behavior, which show what already works and should keep working.

Write a short brief for the reviewer agents: what the change is for, what it should do, anything the owner chose to leave out, and decisions they've already made, with where they made them. Also include anything the owner has said about what should be fixed now and what can wait, even if they weren't talking about this PR. Use the owner's words where you can. If you had to guess at something, say it's a guess.

Only the owner can rule something out of the review. A note from the builder that a known problem is fine doesn't settle it.

If you can't tell what the PR is supposed to do, ask. If nobody can answer, review what you can and say in the PR comment what you couldn't judge.
