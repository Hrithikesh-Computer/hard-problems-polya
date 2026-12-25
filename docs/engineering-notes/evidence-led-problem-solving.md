# Evidence-led problem solving: progress is not a skill score

**Inspected baseline:** [`main` at `ed067bed0848a3dc3cd273cca17d779cb16ee735`](https://github.com/Hrithikesh-Computer/hard-problems-polya/commit/ed067bed0848a3dc3cd273cca17d779cb16ee735).

## Repository model

The repository separates the competitive-programming core from auxiliary laboratories. [ADR-001](../adr/ADR-001-core-and-auxiliary-tracks.md) keeps their progress distinct so an auxiliary experiment is not counted as hard-algorithm mastery.

## Status contract

[ADR-002](../adr/ADR-002-evidence-based-solved-status.md) defines three states: `Attempted`, `Solved`, and `Re-solved`. `Solved` requires complete notes, a brute-force reference with passing randomized stress tests, a correctness argument, and an independent re-solve at least one week later. An implementation file alone is insufficient.

[ADR-003](../adr/ADR-003-no-skill-score.md) rejects converting tracker counts into a skill score, ranking, solve-rate claim, or predicted future performance. The repository has no validated calibration dataset for such claims.

## Workflow and proof

The README describes the core process: read constraints, work examples and edge cases, implement a simple reference, test the main solution, write the correctness argument, and re-solve later without notes. The tracker and dashboard are the source for the current descriptive status.

Documented commands:

```sh
make setup
make test
make lint
```

A current test count or solved count must be tied to a specific commit and completed workflow run. This note intentionally carries no fresh count.

## Failure modes

- Marking a problem solved because code exists.
- Treating an external judge result as the only acceptable evidence.
- Combining auxiliary work with core progress.
- Converting activity counts into a claim about general ability.
- Treating tests of one problem as equivalent proof depth for every tracked problem.

## Revisit criteria

Change the solved-state contract only through an ADR update and tracker/dashboard migration. Any future learning-effectiveness claim requires a defined outcome measure, dataset, protocol, and reproducible evaluation.

## Proof anchors

- `docs/adr/ADR-001-core-and-auxiliary-tracks.md`
- `docs/adr/ADR-002-evidence-based-solved-status.md`
- `docs/adr/ADR-003-no-skill-score.md`
- `tracker.md`
- `README.md`


---

## Editorial provenance

This note is part of the Ritikesh Nimje engineering portfolio. It documents inspected repository artifacts; implementation authorship and third-party attribution remain governed by Git history and the repository's `LICENSE`/`NOTICE` files. The writing convention is consistent across projects: shipped behavior, failure boundary, verification, and open evidence.
