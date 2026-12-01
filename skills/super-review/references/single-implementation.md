# One Implementation Per Operation

A codebase drifts when the same operation exists in several places: two functions that check a Stripe refund's status, six payout paths that each decide whether a payout is held, four writers of a payment's refund totals that each lock their own way. Each copy starts out correct. Then a new rule is added to some copies and not others, and every later change has to remember all of them. Review findings then arrive one path at a time, round after round, and each one gets patched where it was reported.

These copies rarely look alike. They use different names, different queries, and different shapes, so text-similarity tools and a diff-only review miss them. Find them by what they do, across the whole repository.

The architecture lane owns this sweep. Its result is required evidence: an architecture `pass` without an implementation inventory is incomplete and must be reported `owed`.

## Which operations to sweep

List every operation the change adds or modifies that does one of these, named in domain terms rather than by function name:

- **Decides** something about a domain object: eligibility, whether a payout is held, whether a refund is allowed, a price, a fee split, access or permission, a status transition.
- **Reads external state:** calls a third-party API to learn a status, for example retrieving a Stripe refund, dispute, payment intent, or transfer.
- **Writes shared state:** sets a persisted field, status, or total that other code also reads, or performs an external side effect such as a transfer, refund, message, or email.
- **Derives a value** that is shown or stored elsewhere: a computed total, a label, a display status.

Skip pure presentation glue, test helpers, and one-line local transformations.

## How to search

For each operation, search the whole repository, not just the diff, for every other place that does the same thing. Use more than one handle, because the copies do not share names:

- the domain nouns and verbs ("refund", "held", "payout", "eligible");
- every write to the same table, column, or field, including through ORM update calls;
- every call to the same external API method or SDK client;
- every assignment or comparison of the same status or enum values;
- the same constants, thresholds, or magic strings;
- jobs, webhooks, admin tools, scripts, and mobile or web clients, not only the request path the change touches.

The deterministic evidence step supplies a write-site and call-site inventory as a starting point (see the main skill). Treat it as candidates and confirm each by reading the code.

## What to record

Return an `implementation_inventory` in the architecture report (see [output-contract.md](output-contract.md)). For each operation, list every implementation found, with its location and the rule it applies, and say whether they agree. One entry with "only implementation" is a valid and useful result when the search was real; record the handles you searched.

## What counts as a finding

- **The change adds a new implementation of an operation that already exists.** Reuse or extend the existing one. In scope.
- **The change adds or alters a rule in some implementations but not all.** This creates drift now. Report it even when the other copies predate the PR. In scope: the change must either update every copy or route them through one owner.
- **The change creates several implementations itself,** for example the same check written in each of several new paths. In scope.
- **Existing copies already disagree** in a way the change's behavior depends on. Report the observable inconsistency under correctness; report the duplication here.
- **Pre-existing duplication the change only touches.** Record it as a follow-up with the inventory, unless the change's correctness depends on it.

Severity:

- At least `warning` when two or more implementations decide, read, or write money, authorization, payout or refund state, persisted status, or external side effects, and they could disagree. Show the differing rules or the missing rule.
- `blocker` when a demonstrated disagreement can move money, grant access, or corrupt persisted state on a reachable path.
- `improvement` for duplicated pure helpers or display logic that cannot cause a wrong decision or write.

The remediation is one owner for the operation: a single function, service method, or gate that every path calls, under one lock order where state is written, deleting the copies rather than syncing them. Name that owner and every caller that must route through it. When several accepted findings trace back to the same duplicated operation, [root-cause.md](root-cause.md) treats that operation as their root cause.
