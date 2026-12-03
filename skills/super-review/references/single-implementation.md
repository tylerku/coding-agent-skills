# The same job done in more than one place

Codebases drift when the same job is done in several places: two functions that check an outside service's status, six paths that each decide whether an order can ship, four places that update the same total. Each copy starts out right. Then a rule is added to some copies and not others, and from then on every change has to remember all of them. Reviews end up finding the problem one path at a time, and it gets patched one path at a time.

The copies rarely look alike. They have different names, queries, and shapes, so comparing text or reading only the PR misses them. You have to look for them by what they do, across the whole codebase.

## What to look for

For each thing the PR adds or changes, ask whether something else already does the same job. It matters most when the code:

- decides something, such as whether an order can ship, what it costs, or who has access
- asks an outside service for a status
- changes stored data that other code also reads, or does something outside the app, such as taking a payment or sending a message
- works out a value that's shown or stored somewhere else

Display code, test helpers, and small local steps usually don't matter.

## How to find it

Search in more than one way, because the copies don't share a name:

- the words people use for it, such as "order", "ship", or "eligible"
- everywhere that writes the same table or field
- every call to the same outside service
- everywhere that sets or compares the same status
- the same fixed numbers or text
- background jobs, webhooks, admin tools, scripts, and other apps, not only the path the PR changes

This can take a lot of reading in a large codebase. List the matching files before opening them, narrow a search that matches too many, and read the function instead of the whole file. Skip generated code and other people's libraries. If the PR changes more than you can check properly, start with money, access, and stored data, and say what you didn't get to.

## What to report

Say which jobs you looked for, how you searched, and every place you found each one, even when you found only one. Without that, nobody can tell a clean result from a search that didn't happen.

It's a problem when:

- the PR adds another way to do a job the codebase already does
- the PR changes a rule in some copies and not others, even if the copies were there before
- the PR itself does the same job in several places
- the existing copies already disagree, and the PR depends on them agreeing

If the PR only touches duplication that was already there, mention it, but it doesn't have to be fixed here.

The fix is usually one place that does the job, with everything else calling it and the copies deleted. Say where that should be and what would need to call it.
