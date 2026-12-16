# ADR-001: Separate core and auxiliary tracks

- Status: Accepted
- Date: 2026-12-16

## Context

The repository contains competitive-programming problems alongside AI, control, crypto, geometry, physics, Kaggle, and experimental work. Counting every track as equivalent would make the core progress totals misleading.

## Decision

Keep the hard-algorithm track and auxiliary tracks distinct in the tracker and dashboard. Move an auxiliary project to its own repository if it grows into a full project or independent community.

## Alternatives

- Count all work in one progress total.
- Split every auxiliary topic into a separate repository immediately.

## Consequences

- The dashboard communicates core algorithm progress separately from auxiliary activity.
- Auxiliary work remains discoverable without being described as equivalent to hard-problem mastery.
- A future repository split may require updating links and the dashboard source.

## Evidence

See the repository scope and generated progress dashboard in the [README](../../README.md).
