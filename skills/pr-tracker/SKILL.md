---
name: pr-tracker
description: Create and keep up to date a standard visual page that shows, with a tab for each of the owner's projects, every pull request being built, grouped by feature, which one we're on, whether each was super reviewed and smoke tested, what's left, and what needs the owner. Use as soon as a plan for a feature, milestone or migration comes to two or more PRs, even if nobody asks for a tracker, and again whenever one of those PRs starts, opens, gets reviewed or tested, merges or changes scope, or the owner asks where things stand. Also use for any request for a PR checklist, build tracker or progress page. Do not use for a single PR or for triaging unrelated PRs.
---

# PR Tracker

The owner steps away for hours and comes back to features that take many PRs. This page has to tell them in a few seconds where the work is, which PR is which, and what they need to do.

Every tracker looks the same because the page comes from a fixed template. You write only the content. Don't edit the template or write your own page.

## Make the tracker

1. Write the content as `tracker.json`, in the shape of [assets/example.json](assets/example.json). Name each project after its repository. Give each feature an entry in the project's `features` and list its PRs in the order you'll build them, including ones already merged. A large feature can be split into parts, such as "Gift cards: selling".
2. Build the page:

   ```bash
   python3 <this skill's directory>/scripts/build.py tracker.json tracker.html
   ```

   The script stops if something is missing or too long. Shorten by cutting what the owner doesn't need, not by squeezing words together.
3. Publish it and give the owner the link. In Claude Code, read [references/claude-code.md](references/claude-code.md) first. If you can't publish pages, give them the HTML file.

## Keep it current

Update the page as you build, not just at the end. The owner may look at any time, so publish again as soon as any of these happens:

- A PR starts, opens for review or merges.
- A super review or smoke test starts or finishes.
- The plan changes.
- A question for the owner comes up or gets answered.

Before you end your turn, make sure the page is right. Check the PRs' real states on the code host first (for example with `gh pr view`); they may have merged while you were idle.

There is one tracker for all the owner's projects, with a tab for each. If it exists, add to it instead of making another: your project if it isn't there, and new features to your project. Change only your own project; other sessions keep theirs. If all there is is an older hand-made page, move its work into the tracker and tell the owner.

When a feature is finished (every PR merged, super reviewed and smoke tested, and every step after the PRs done), `build.py` removes it, and removes a project with nothing left. Don't keep finished features around.

When you mention one of these PRs in chat, use its number from the tracker along with its PR number, like "PR 4 of 10 (#207)".

## Write the content

Write for someone who hasn't thought about this since yesterday.

- `now`: for each project, what just happened and what's happening next. `goal` is optional: what the project's open work adds up to.
- `summary`: what changes for the people using the product. If nobody sees a change, say what it makes possible.
- `status`: `planned`, `building`, `review` (the PR is open and built) or `merged`.
- `superReview` and `smokeTest`: needed on every PR that isn't `planned`. Go by the latest report, usually a comment on the PR, not by memory.
  - `none`: no full one was run. Other reviews, CI and quick manual checks don't count.
  - `running`
  - `done`: it finished, and nothing it found still has to be fixed before merge. Small fixes made afterward are fine if they were checked.
  - `stale`: it finished, but the PR was then redesigned or gained behavior it never covered.
  - `skipped`: the owner agreed it isn't needed, or there is nothing to run, such as a smoke test for a docs change.
- `needsYou`: something only the owner can do or decide, worded so they can answer it from the page. Merging counts if the owner does the merging. Put it on the PR it belongs to (a list if there are several), or on the project if it belongs to no PR. Remove it once it's answered.
- `does` and `how`: shown when the owner expands a PR. `does` is the behavior it adds. `how` is the approach and the choices worth knowing, not a list of files.
- `checks`: what the reviews and tests found that the owner would want to know. Leave it out if there is nothing.
- `release`: a feature's steps after its PRs, such as a staging test.
- `later`: what was deliberately left out of a feature.

In your text, refer to PRs by name instead of tracker number, because the numbers shift when a PR is added. Leave out commit hashes, review round counts and finding IDs. They belong in the PR.
