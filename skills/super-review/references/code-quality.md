# Code quality and conventions

Review whether the implementation is the simplest clear expression of the required behavior and follows the repository's conventions.

## Examine

- Names communicate domain intent and distinguish concepts that have different invariants or lifecycles.
- Functions, components, modules, and types remain focused and appropriately sized for the project.
- Control flow is readable; compound conditions, nesting, mutation, and early exits make intent clear.
- Duplication is removed when it represents one concept, but unrelated code is not forced behind a premature abstraction. Behavioral duplication, meaning the same decision, status read, or state write implemented differently in several places, belongs to the architecture lane's sweep in [single-implementation.md](single-implementation.md); route any you notice there rather than judging it as style.
- Types make invalid states difficult to represent; casts, broad types, nullability, and unchecked assumptions are justified.
- Comments explain only non-obvious reasons or constraints and do not restate the code.
- Existing invariant, ordering, compatibility, workaround, and safety comments are treated as local contracts. Verify that the change still satisfies them, or that a stronger current requirement explicitly supersedes them.
- Dead code, debug scaffolding, commented-out code, accidental generated artifacts, and unrelated churn are absent. Every new field, method, export, flag, and selected column is read by production code, not only by tests. Two fields that always encode the same state count as one too many.
- Errors are handled at the right layer with useful context and without being swallowed or duplicated.
- Logging uses the project's dedicated logging abstraction when one exists or is required. Prefer structured context, intentional levels, and redaction. Flag direct `console.log`, `console.error`, raw stdout/stderr, or equivalent calls when they bypass that policy.
- Formatting, file placement, imports, exports, naming patterns, and framework idioms match local precedent.
- The implementation avoids unnecessary indirection, configuration, dependencies, and cleverness.

## Code smells

Code this PR adds or changes should not contain obvious code smells. This list is a starting point; flag any other smell that makes a function, class, or component harder to read, change, test, or extend. Boundaries, coupling, ownership, and module responsibilities belong to architecture.

- A function, class, or component doing more than one job.
- Long parameter lists, and boolean or mode arguments that switch one function between jobs.
- The same group of values passed around together that should be one type.
- Money, IDs, statuses, or units carried as bare strings or numbers where the project has, or clearly needs, a type.
- Unnamed magic numbers and strings.
- A growing if/switch over a type or status where the project uses a lookup or polymorphism.

A smell this PR introduced is at least `warning`, so it is adjudicated and repaired; state its concrete cost. A pre-existing smell the PR only touches is an `improvement`. A style preference with no local rule or precedent is not a smell.

## Evidence standard

The project defines its exact conventions and logger APIs. Cite the local rule or established pattern when possible. Tie a finding to readability, maintainability, diagnosability, or defect risk; do not request cosmetic churn with no material benefit.
