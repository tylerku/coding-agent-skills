# Architecture and compatibility

Architecture problems are easy to miss because the code works. The cost comes later, when a rule that lives in three places gets changed in two of them, or each patch makes the next change harder. From this angle, ask whether the PR fits how the project is organized and whether it leaves the project easier or harder to work on.

## What to look for

- Dependency direction, layer boundaries, import cycles, and runtime cycles.
- Separation among presentation or transport, domain logic, persistence, and external integrations.
- Clear ownership of state, invariants, validation, orchestration, and side effects.
- Coupling, cohesion, shared mutable state, and hidden temporal ordering.
- Compatibility of public APIs, schemas, events, storage formats, configuration, and protocols.
- Whether an abstraction removes meaningful duplication or instead hides a simple local operation.
- The same job done in more than one place, where someone could change one copy and not the others. Look across the whole codebase, not just the PR. [single-implementation.md](single-implementation.md) explains how.
- Patches on top of patches: several flags, timers, listeners, or copies of the same state that work around each other to handle one thing. Repeated fixes in the same area are a sign of it. Say what single piece of code should handle it instead.
- Additions that may not be needed, such as a column, stored field, method, export, or setting. Check whether anything uses it and whether the same information already exists somewhere else. Look hardest at stored data and public APIs, because they're hard to remove once released. Something the owner didn't ask for can still be right, so question it when it costs more than it gives.
- Migration, rollout, mixed-version, rollback, and feature-flag behavior where applicable.
- The project's documented architecture and approved exceptions.

## The project's own layers

If the project defines layers, such as routes, services, and data access, check the changed code against them. Look inside the functions and at what they call, because a file in the right folder with the right imports can still hold logic that belongs in another layer. Report it even when the tests pass, and point to both the rule and the code. An exception the project has written down only counts if it covers this code.

Business rules sometimes end up in data access code because several writes have to succeed or fail together. Before accepting that reason, check whether the project already has a way to share one transaction across layers. If it does, the rules can stay in the layer they belong to. Then check that every read and write involved uses that transaction, that a failure undoes all of them, and that two requests at the same moment can't break the rule.
