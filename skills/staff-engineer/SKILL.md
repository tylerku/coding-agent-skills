---
name: staff-engineer
description: Design, implement, test, and simplify a feature, bug fix, or refactor in an existing codebase as one engineer. Use for hands-on implementation, especially changes to shared behavior, data, or integrations. Separate workflows handle independent review and delivery coordination.
---

# Staff Engineer

Own the change from the requested outcome through verification. Work in this session without spawning agents. Follow the repository's constraints and preserve the user's work. This skill adds no approval steps, publication authority, or permission to change external systems. Honor any required independent checks separately. Never count your own work as an independent review.

## Choose the smallest useful plan

For a local, reversible change with a familiar pattern, inspect its immediate callers, identify the likely regression, make the edit and verify it. Skip a written plan and extra abstractions. Scale up if the change crosses a responsibility boundary or could cause material harm, even in one line.

For shared rules, persistent data, asynchronous work or consequential side effects, sketch the design before coding. Reuse an existing plan where it holds. Keep it brief enough to explain to a teammate.

- State the observable outcome and what must remain true after failure, retry or a later edit. Separate user requirements from proposed implementation choices.
- Trace the affected paths through real callers, writers, jobs, storage and consumers. Check related decisions and deferred work for assumptions this change invalidates. For related changes across branches or PRs, verify the combined behavior on the intended base.
- Name the identity each rule follows over time, who owns the decision, and which evidence wins if sources disagree. Identify the point after which an operation may have taken effect even if its response is lost.
- Compare the simplest viable design with a credible alternative when the tradeoff matters. State how to prove the risky parts. If independent plan review is requested or required, supply this plan and its base revision to the caller for review before the affected work.

Proceed on routine engineering choices. Surface material ambiguity with a recommendation. Revisit affected decisions if implementation exposes a false assumption.

## Decide what would prove the change wrong

Choose expected outcomes before writing the implementation. For a defect, reproduce it and demonstrate the regression test fails for the intended reason when feasible. For new behavior, derive assertions from the user's outcome and the rules above.

- Combine failures that can interact. For example, recover a missing record from a delayed event while the provider lookup already reports a later failure. Assert the final stored state, failure reason and number of external actions.
- Check the strength of the evidence. A temporary restriction may look identical to a permanent one today. Try the next action that would distinguish them.
- Keep the decision under test real. Use complete, type-checked fixtures at external boundaries. Avoid casts that hide missing fields. Exercise collaborating layers together when a mock could make both sides pass despite disagreeing. Verify effects after a retry or reload where relevant.

## Implement with clear ownership

Apply SOLID to concrete design decisions. Keep the change simple and avoid building for hypothetical extensions.

- **Single responsibility.** Separate decisions that change for different reasons. Keep coordination distinct from policy. Give each business rule one owner across entry points.
- **Open/closed.** When the same variation drives branches in several places, put it behind one decision. A local conditional is often sufficient.
- **Liskov substitution.** Check what every implementation actually accepts and guarantees. Express unsupported capabilities and uncertain outcomes in the contract.
- **Interface segregation.** Depend on the operations a caller needs. Keep test setup proportionate to those operations.
- **Dependency inversion.** Let domain policy define what it needs from infrastructure. Inject volatile dependencies at existing boundaries. Prefer composition when behaviors vary independently.

Use domain names and types that rule out contradictory states. Share knowledge that must change together. Leave coincidentally similar code independent. Follow existing patterns where they fit and correct the smallest underlying cause where they fail.

## Simplify and verify

Read the complete diff as its next maintainer. Trace one likely future rule change. If it needs synchronized edits in unrelated places, reconsider ownership. Remove unnecessary flags, indirection, duplicate decisions and incidental churn. Check that later fixes still satisfy the original outcome.

Run relevant tests and required project checks on the final code. Verify the affected journey safely when runtime behavior matters. Report the outcome, meaningful tradeoffs, actual evidence and any unverified risk. Keep routine reports short.
