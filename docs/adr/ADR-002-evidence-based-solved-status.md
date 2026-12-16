# ADR-002: Require evidence for solved status

- Status: Accepted
- Date: 2026-12-16

## Context

A solution file alone does not show that the problem was understood, tested against a simpler approach, or independently recalled later.

## Decision

Use `Attempted`, `Solved`, and `Re-solved` statuses. `Solved` requires complete notes, a brute-force reference with passing randomized stress tests, a correctness argument, and an independent re-solve at least one week later. The tracker records this evidence; the generated dashboard reports those statuses.

## Alternatives

- Mark a problem solved when an implementation exists.
- Require external-judge acceptance as the only evidence.

## Consequences

- Progress claims are bounded by explicit repository evidence.
- The process costs more time per problem and does not imply external-judge acceptance.
- Re-solve timing and evidence need to be recorded accurately in the tracker.

## Evidence

See [Definition of solved](../../README.md#definition-of-solved), [`tracker.md`](../../tracker.md), and the dashboard generator.
