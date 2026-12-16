# Hard Problems, Polya's Way

[![Python Tests](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/python-tests.yml/badge.svg)](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/python-tests.yml)
[![CodeQL](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/codeql.yml/badge.svg)](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/codeql.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A practice repository applying George Pólya's *How to Solve It* to difficult algorithm problems. Competitive programming and algorithm implementation are the primary focus. AI, control, crypto, Kaggle, geometry, and physics work live here as clearly labeled auxiliary laboratories; it is not counted as ordinary algorithm mastery.

**Goal:** build deep problem-solving ability. Few problems, studied thoroughly, beat many problems solved shallowly.

## Repository scope

- **Core track:** LeetCode Hards, contest problems, CSES, Kattis, and similarly demanding algorithm questions.
- **Auxiliary tracks:** AI, control, crypto, geometry, physics, Kaggle, and experiments. They develop transferable skills, but their output does not use the same difficulty or verification standard as a competitive-programming solution.
- **Future split:** if an auxiliary track develops a full project or independent community, move it to a separate repository rather than using it to inflate the core dashboard.

## Definition of solved

Mark a problem `Solved` only when all four conditions hold:

1. `notes.md` is complete through Phase 4 and records the key insight in one sentence.
2. `brute.py` exists and a randomized stress test against it passes.
3. The notes contain a correctness argument.
4. The solution is independently re-solved without notes at least one week later.

Use `Attempted` until all four conditions are evidenced. Use `Re-solved` after
the one-week solve has been followed by a later scheduled independent re-solve.
The tracker records evidence; code existing by itself is not a solved claim.

> Ratings change over time and differ by site. Verify the current platform
> rating before adding a problem to `tracker.md`; candidate lists are historical,
> not guarantees.

## 1. What Counts as Difficult

| Platform | Filter |
|---|---|
| LeetCode | Difficulty = **Hard** (and contest Q4) |
| Project Euler | Difficulty rating **40%+**; sort by difficulty in the archive. Early problems (roughly up to #300) may have inflated ratings, so use your judgment. |
| Kattis | Difficulty **7.0+** |
| Codeforces | Problem rating **1900+** |
| AtCoder | ABC problems F/G, ARC B and above |
| CSES | Advanced Techniques and later sections |

AI, control, crypto, Kaggle, geometry, physics, and probability are auxiliary
tracks and are not included in the hard-algorithm criteria or headline totals.
## 2. Pólya's Four Phases

| Phase | Question | Write down |
|---|---|---|
| 1. Understand | What is the unknown? What is given? What is the condition? | Unknown, data, constraints, a small example, problem in your own words |
| 2. Plan | Have I seen this or part of it before? Can I solve a simpler or special case first? | Related problems, simpler variants, candidate strategies |
| 3. Carry out | Is each step correct, and can I prove it? | Code and a short correctness argument |
| 4. Look back | Can I check the result, derive it differently, or reuse the method? | Complexity, alternatives, lessons, pattern notes |

Heuristics checklist:
- Restate the problem in different words.
- Draw a figure or work a small case by hand.
- Split the condition into parts; ask whether each can be satisfied alone.
- Solve a simpler problem first (small n, one dimension, fewer constraints).
- Solve a related problem (more general, more special, or analogous).
- Work backwards from the unknown.
- Introduce an auxiliary element (extra variable, sorted copy, prefix sums, graph model, invariant).
- Ask whether the result or method can solve another problem.

## 3. Adjustments for Hard Problems

1. **Time budget:** 2–4 hours per problem, spread over several sessions. Sleeping on it is part of the method.
2. **Phase 1 and 2:** spend at least 40% of the time here. Most hard problems are solved on paper.
3. **Hint ladder:** use only the next step when stuck for 45+ minutes:
   1. Re-read the statement and constraints; constraints often reveal the complexity.
   2. Look at topic tags only.
   3. Read one hint or the first line of the editorial.
   4. Read the full editorial, close it, and implement from memory the next day.
4. **Always write a brute force first**, then use it for random stress tests against the fast solution.
5. **Prove or argue correctness** in Phase 3. A hard problem solved by luck teaches nothing.
6. **Record the key insight in one sentence.** If you can't, you haven't understood the solution yet.
7. **Prerequisites:** if a problem needs a technique you don't know, pause and learn it on an easier problem, then return. This is Pólya's “solve a related, simpler problem.”

## 4. Repository Structure

```text
hard-problems-polya/
├── README.md
├── TEMPLATE.md
├── tracker.md
├── problem-lists.md
├── retrospective.md
├── tests/
├── patterns/
│   ├── binary-search-on-answer.md
│   ├── dp-intervals.md
│   ├── dp-bitmask.md
│   ├── monotonic-stack-queue.md
│   ├── segment-tree-bit.md
│   ├── graph-shortest-paths.md
│   ├── union-find.md
│   ├── number-theory.md
│   ├── geometry-primitives.md
│   ├── convex-hull-sweep-line.md
│   ├── numerical-precision.md
│   ├── ode-integration.md
│   ├── pde-finite-difference.md
│   ├── monte-carlo.md
│   └── ml-validation-strategy.md
├── leetcode/0004-median-of-two-sorted-arrays/
│   └── notes.md  # link to the canonical study in median-two-sorted-arrays-polya
├── project-euler/
├── kattis/
├── codeforces/
├── atcoder/
├── cses/
├── geometry/
├── physics/
├── kaggle/
├── ai/
├── experiments/
├── benchmarks/
├── scripts/
├── reviews/
└── .github/workflows/
```

Name problem folders `<number>-<slug>`.

## 5. Per-Problem Template

Copy [`TEMPLATE.md`](TEMPLATE.md) into a problem folder as `notes.md`. Every note should include a plain-language introduction, a concrete use-case story, and a problem statement listing inputs, the required result, and verified constraints or evaluation criteria. For geometry and physics problems, include the setup block from that template between Phase 2 and Phase 3.

## 6. Candidate lists and queue

The full historical candidate lists are in [`problem-lists.md`](problem-lists.md).
They are not a current queue: platform pages were unavailable for rating checks,
so no "next 10" is published until ratings can be verified.
Project Euler implementations and derive-and-code write-ups are limited to
Problems #1–100.

## 7. Weekly Routine

**Four-week tooling freeze:** do not add new infrastructure, workflows, trackers, benchmarks, or badges during the next month. The only tooling work allowed is correcting a failing existing check or measuring independent solves.

The target is one main algorithm problem per week. A second is optional only
after the first meets the solved definition; do not plan for 2–4 hard problems
when each one takes 2–4 hours across several sessions.

| Day | Activity |
|---|---|
| Mon | Phase 1–2 of the main problem (paper only, no code) |
| Tue–Wed | Phase 3: brute force, then fast solution |
| Thu | Phase 4, notes, and stress tests |
| Fri | Optional auxiliary-track work only after the main problem is complete |
| Sat | Timed contest or independent re-solve practice |
| Sun | Weekly review, one old re-solve, and evidence capture |

## 8. Spaced Repetition

Re-solve each hard problem without notes after 1 week, 1 month, and 3 months. If a re-solve fails, reset the schedule and review the pattern file.

Tracker columns are `#`, `Platform`, `Problem`, `Rating`, `Tags`, `Started`,
`Last worked`, `Hint level`, `Next review`, and `Status`. Status values are
`Attempted`, `Solved`, and `Re-solved`. The dashboard counts only core
algorithm platforms; auxiliary work is shown separately.

## 9. Weekly Review

Create `reviews/YYYY-Www.md` with: verified solves / attempted problems; highest hint level used and why; which Pólya step was skipped or rushed; missing prerequisite technique; new patterns; repeated mistakes; evidence of any solve-time change; and next week's plan.

See [`retrospective.md`](retrospective.md) for the running Pólya review. Record
measured times and hint levels; leave judgments open until there is evidence.

## 10. Pattern Notebook

Each `patterns/*.md` entry should record:
- **Recognise it when:** keywords in statement / constraints.
- **Core idea:** the reusable reasoning.
- **Template code:** a compact implementation or a link.
- **Problems that used it:** links to folders.
- **Common pitfalls:** edge cases and failure modes.

This is the answer to Pólya's question “Have you seen it before?”

## 11. Progress Dashboard

<!-- tracker-dashboard:start -->
<!-- Generated from tracker.md by scripts/generate_dashboard.py. -->
**Algorithmic problems — tracked:** 11 | **Attempted:** 11 | **Solved:** 0 | **Re-solved:** 0

Only LeetCode, Codeforces, AtCoder, CSES, Kattis, and Project Euler are included above.

| Platform | Tracked | Attempted | Solved | Re-solved |
|---|---:|---:|---:|---:|
| AtCoder | 1 | 1 | 0 | 0 |
| Codeforces | 2 | 2 | 0 | 0 |
| CSES | 2 | 2 | 0 | 0 |
| Kattis | 2 | 2 | 0 | 0 |
| LeetCode | 3 | 3 | 0 | 0 |
| Project Euler | 1 | 1 | 0 | 0 |

### Side projects

These tracks are tracked separately and excluded from algorithmic-problem totals.

| Platform | Tracked | Attempted | Solved | Re-solved |
|---|---:|---:|---:|---:|
| AI | 14 | 14 | 0 | 0 |
| Control | 1 | 1 | 0 | 0 |
| Crypto | 1 | 1 | 0 | 0 |
| Geometry | 3 | 3 | 0 | 0 |
| Kaggle | 9 | 9 | 0 | 0 |
| Physics | 4 | 4 | 0 | 0 |
| Probability | 1 | 1 | 0 | 0 |
<!-- tracker-dashboard:end -->

This snapshot is generated from `tracker.md`; do not edit the counts by hand. Update the tracker and run `python scripts/generate_dashboard.py`. CI checks that the generated section is current.

## 12. Getting Started

Use Python 3.12–3.14. For OS-neutral setup, optional dependencies, and
validation commands, see [`CONTRIBUTING.md`](CONTRIBUTING.md). Start with the
LeetCode 4 folder: read the problem, implement brute force, then compare the
optimized solution against randomized tests. The canonical LeetCode 4 solution
and notes are maintained in this repository; the companion repository is for
variant studies.

## References

- G. Pólya, *How to Solve It* (1945).
- LeetCode, Project Euler, Kattis, Codeforces, AtCoder, CSES, Kaggle.
