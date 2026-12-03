# What to report back

Your report goes to people who haven't seen what you've seen. One will check whether each problem you found is real. Another, the judge, will decide whether it's worth fixing and how. They need your reasoning as well as your conclusions, so explain it the way you would to another engineer, in your own words.

The rest of this page describes what usually helps them. It isn't a format to follow. Organize your report however explains things best, and include anything else you think would help the agents or people reading it, even if it isn't mentioned here. That could be something you noticed about the codebase, a question the PR raises, or context that would help whoever makes the fixes.

If you reviewed the PR from more than one angle, make it clear which angle each part of your report is about.

Give your overall opinion of the PR from each angle. Is this how you'd want it built? Say what's good and should be kept, and what worries you, even if you can't point to a specific bug. Say what you looked at, so the reader knows what your opinion is based on.

Explain each problem you found. Point to the file and line, describe the exact situation that causes it, and walk through what goes wrong. Say who would run into it, how likely that is, and what it would cost them. Say how you know: whether you ran it, followed it through the code, or only suspect it.

Explain what you think should be done about it and why. The best fix might be one line, a redesign, or deleting code. If there's more than one good option, describe them and say which you'd choose.

Say what you're unsure about and what you couldn't check. "I think this can happen, but I couldn't confirm it" is useful to the reader. If you found no problems, say why you're satisfied. Don't look for something to report just to have a finding.

Write enough that the reader can understand each problem without repeating your work, and leave out anything that doesn't help them do that.
