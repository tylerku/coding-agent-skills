# Publishing in Claude Code

Publish `tracker.html` with the Artifact tool, using the icon `checklist`. The template already follows the page rules, so skip the design skills and don't restyle it. Keep `tracker.json` and `tracker.html` in the scratchpad directory, not in the project.

To update a tracker this session made, edit `tracker.json`, build again and publish the same file path.

To continue a tracker from another session:

1. Find it by its title, "PR Tracker", with the Artifact tool's `list` action, unless you were given the link.
2. Read it. The content is the JSON in the page's `tracker-data` script. If the read saved the page to a file, run `build.py --extract page.html tracker.json`; otherwise copy the JSON into `tracker.json`.
3. Edit, build and publish with the tracker's `url`, so the owner's link keeps working.

Sessions in other projects publish to the same tracker. If a publish is refused because a newer version exists, read it again, redo your own project's changes on it and publish again. Never resend the old content.
