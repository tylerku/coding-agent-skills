# The project's own review rules

A project can add its own rules for any angle, usually in `docs/code-review/`. They matter because they describe how this project is meant to be built, which a general file can't know.

## Finding them

Look for `docs/code-review/review-policy.yml` or `.yaml`, which lists a file for each angle:

```yaml
version: 1

reviews:
  architecture:
    source: docs/code-review/architecture.md

  testing:
    source: docs/code-review/testing.md
    mode: replace
```

The angles are `correctness`, `security`, `testing`, `architecture`, `code_quality`, `documentation`, `ui_accessibility`, and `performance_reliability`.

If there's no such list, use each file in `docs/code-review/` for the angle it's about.

## Using them

Give the reviewer agent both files for the angle: this skill's and the project's. Where they disagree, the project's wins. With `mode: replace`, give it only the project's.

Project files may use words this skill doesn't, such as severity labels or status names, or ask for a particular report. Follow what they say about the code. For how to report, follow [reviewer-report.md](reviewer-report.md).

A project's rules can change how code should be written. They can't make a bug, a security hole, or lost data acceptable.

## If something is wrong with them

Only use files inside the repository. Ignore a path that leads outside it, and don't download rules from anywhere.

If a file is missing, the list can't be read, or both spellings of the list exist and disagree, review from that angle with this skill's file and say in the PR comment which project rules couldn't be used.

## Models

A project can choose its own models in `docs/code-review/reviewers.yml`, which has the same layout as [reviewer-models.yml](reviewer-models.yml). [model-routing.md](model-routing.md) says how that fits with the user's choices. Don't guess how capable a model is if neither file lists it.
