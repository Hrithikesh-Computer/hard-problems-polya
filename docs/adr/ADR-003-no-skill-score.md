# ADR-003: Keep progress claims descriptive, not predictive

- Status: Accepted
- Date: 2026-12-16

## Context

The tracker records problem attempts and the evidence required for `Solved`
and `Re-solved`. A count of completed problems is not a validated measure of
skill, learning rate, or likely performance on future problems.

## Decision

Publish only the tracker states and counts defined by the repository's
evidence rules. Do not convert them into a skill score, ranking, solve-rate
claim, or predicted outcome.

## Alternatives

- **Rejected: publish a single mastery score derived from problem counts.**
  The repository has no validated dataset, calibration method, or controlled
  measurement showing that such a score predicts ability; it would turn
  activity into an unsupported claim.
- **Publish only an unqualified count of solution files.** This is easy to
  compute but ignores the repository's distinction between attempts,
  evidence-backed solves, and later independent re-solves.

## Consequences

- The dashboard reports transparent tracker categories, not inferred ability.
- The evidence standard takes more effort to maintain and still does not
  establish external-judge acceptance or measured learning improvement.
- Future learning claims require a defined measure and reproducible evidence,
  not a renamed progress count.

## Evidence

See the [README definition of solved](../../README.md#definition-of-solved),
[progress dashboard](../../README.md#11-progress-dashboard), and
[tracker](../../tracker.md).
