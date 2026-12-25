# Hard Problems, Polya's Way

[![Python Tests](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/python-tests.yml/badge.svg)](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/python-tests.yml)
[![CodeQL](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/codeql.yml/badge.svg)](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/codeql.yml)
[![Security](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/security.yml/badge.svg)](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/security.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A practice repository applying George Pólya's *How to Solve It* to difficult algorithm problems. Competitive programming and algorithm implementation are the primary focus. AI, control, crypto, Kaggle, geometry, and physics work live here as clearly labeled auxiliary laboratories; it is not counted as ordinary algorithm mastery.

**Goal:** build deep problem-solving ability. Few problems, studied thoroughly, beat many problems solved shallowly.

This repository applies Pólya's four phases across a broad set of algorithm
problems and evidence levels. When one problem warrants a deeper independent
study, it links to a focused repository instead of duplicating the complete
analysis here. The
[median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya)
repository is that deeper study of LeetCode 4: it contains the partition
derivation, merge reference, traces, contract variants, and differential tests.
This repository remains the entry point for the broader solve-review-retest
workflow; the focused repository is the authoritative median-specific source.

> **Portfolio role — supporting engineering capability:** correctness practice, invariants, differential testing, and evidence-led evaluation. This is a supporting foundation for the four AI-systems pillars, not an AI product or deployment claim.

## At a glance

- **What:** A study repository for hard algorithms and clearly separated research mini-projects.
- **Run:** `make setup` → `make test` → `make lint`
- **Not:** A reusable algorithm service, a universal correctness oracle, or a claim that every tracked problem is solved.

### Verification

Do not treat a README test count as current unless it is tied to a commit and a completed CI run. The [Python test workflow](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/python-tests.yml) is the source for current remote test status. The [evidence ledger](docs/EVIDENCE.md) records local verification and claim-specific limitations.

A passing suite does not mean every tracked problem has identical test depth or proof completeness; implementations and core entries vary in maturity and are linked separately above.

## Package release

The `hard-problems-polya` distribution is built by
`.github/workflows/publish.yml` when a GitHub Release is published. That
workflow publishes to PyPI through Trusted Publishing (OIDC). The package has
not been released, and the account-side PyPI publisher configuration has not
been independently verified.

Before creating a release, configure a PyPI pending publisher with:

- Owner: `Hrithikesh-Computer`
- Repository: `hard-problems-polya`
- Workflow: `publish.yml`
- GitHub environment: `pypi`

Then verify that the project name is available and inspect the built wheel and
source distribution. Publishing a GitHub Release triggers the PyPI workflow;
do not publish a release until the publisher and package name are confirmed.
After a successful first release, install with
`python -m pip install hard-problems-polya`.

## Start Here

The **core problem-solving track** is the primary entry point. Start with a
problem, then follow its notes, implementation, reference, tests, complexity,
and correctness argument. Status labels are evidence labels, not a count of
mastered topics: the current tracker is 44 `Attempted`, 0 `Solved`, and 0
`Re-solved`.

The repeatable process is:

1. Read the source and constraints.
2. Work one small example and one edge case.
3. Implement a simple reference first.
4. Build and test a main solution.
5. Write and check the correctness argument.
6. Re-solve later without notes.

### Example: Median of Two Sorted Arrays

The [median study](leetcode/0004-median-of-two-sorted-arrays/notes.md) is a
representative trace of the Pólya workflow:

1. **Understand:** preserve rank, edge cases, duplicates, and equal/unequal
   array lengths in the written contract.
2. **Plan:** compare merge and partition approaches, then derive the forced
   cut in the second array.
3. **Carry out:** search the smaller array while maintaining the invariant
   that every left value is at most every right value.
4. **Look back:** use a merge/sorted reference and differential tests to check
   partitions, then test empty sides and one-element, duplicate, and unequal
   arrays.

This example is evidence of the process, not a claim of external judge
acceptance. Its correctness argument and independent reference are linked in
the core problem table below.

Auxiliary AI, Kaggle, geometry, physics, control, crypto, and probability work
is listed after this section and is not a substitute for core algorithm evidence.

### How to read the tracker counts

The tracker currently reports 44 `Attempted`, 0 `Solved`, and 0 `Re-solved`. These are intentionally conservative workflow states:

- **Attempted** means work has been started and recorded.
- **Solved** requires the repository's defined evidence threshold for the specific problem; an implementation alone is insufficient.
- **Re-solved** requires a later independent attempt without relying on the original notes.

These counts are not a rating, contest ranking, measure of general programming ability, or external-judge acceptance report. The repository's value is the inspectable process: problem framing, a simpler reference, invariants, correctness arguments, tests, and later independent re-solving.

For a concrete worked example, start with [Median of Two Sorted Arrays](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya), the focused repository that contains the detailed partition derivation and contract variants.

## Core Problem-Solving Track

Each row links to the problem's source and repository evidence. The supporting
notes describe the Pólya phases; the implementation and test files make the
result repeatable locally. “Correctness” means the repository contains a
written invariant or proof argument, not that the problem is solved or accepted
by an external judge.

| Problem | Source | Main solution | Reference and tests | Complexity and important edge cases |
|---|---|---|---|---|
| [Median of Two Sorted Arrays](leetcode/0004-median-of-two-sorted-arrays/notes.md) | [LeetCode 4](https://leetcode.com/problems/median-of-two-sorted-arrays/) | [Canonical implementation](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/src/median_variants_polya/median_partition.py) | [Canonical derivation](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/articles/01-partition-and-order-statistics.md), [tests](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/tree/main/tests) | Binary-search partition: `O(log(min(m,n)))` time and `O(1)` auxiliary space. The partition invariant keeps every left value at most every right value. Test empty arrays, one-element arrays, duplicates, unequal lengths, and values from only one side. |
| [Diophantine Equation](project-euler/0066-diophantine-equation/notes.md) | [Project Euler 66](https://projecteuler.net/problem=66) | [solution.py](project-euler/0066-diophantine-equation/solution.py) | [brute.py](project-euler/0066-diophantine-equation/brute.py), [test_solution.py](project-euler/0066-diophantine-equation/test_solution.py) | Continued-fraction convergents find the first Pell solution for each nonsquare `D`, then compare `D <= 1000`. Cost depends on period length and integer bit growth. Test perfect squares, `D = 2, 3, 13`, `y = 0` exclusion, and the known maximum at `D = 661`. |
| [Convex Hull](kattis/convex-hull/notes.md) | [Kattis Convex Hull](https://open.kattis.com/problems/convexhull) | [solution.py](kattis/convex-hull/solution.py) | [brute.py](kattis/convex-hull/brute.py), [test_solution.py](kattis/convex-hull/test_solution.py) | Monotonic chain: `O(n log n)` time and `O(n)` space, using exact cross products. Pop a point whenever the new turn is non-left, which proves that it is neither an extreme vertex nor a required boundary point. Test duplicates, collinear boundary points, one point, two points, and empty input cases. |
| [Restore Permutation](codeforces/1208d-reconstruct-permutation/notes.md) | [Codeforces 1208D](https://codeforces.com/problemset/problem/1208/D) | [solution.py](codeforces/1208d-reconstruct-permutation/solution.py) | [brute.py](codeforces/1208d-reconstruct-permutation/brute.py), [test_solution.py](codeforces/1208d-reconstruct-permutation/test_solution.py) | Right-to-left Fenwick reconstruction: `O(n log n)` time and `O(n)` space. The weighted remaining-prefix invariant uniquely identifies the next value. Test `n = 1`, all-zero sums, descending sums, negative sums, and sums outside the remaining total. |
| [Ai + Bj + Ck = X](atcoder/abc315-g-1d-country/notes.md) | [AtCoder ABC315 G](https://atcoder.jp/contests/abc315/tasks/abc315_g) | [solution.py](atcoder/abc315-g-1d-country/solution.py) | [brute.py](atcoder/abc315-g-1d-country/brute.py), [test_solution.py](atcoder/abc315-g-1d-country/test_solution.py) | Fix `i`, reduce `j,k` to a modular arithmetic progression, and count its bounded terms in `O(n log C)` time with `O(1)` auxiliary space. Test sums below/above bounds, modular infeasibility, common factors, and random exhaustive triples. |
| [Reachability Queries](cses/advanced-techniques-reachability-queries/notes.md) | [CSES 2143](https://cses.fi/problemset/task/2143) | [solution.py](cses/advanced-techniques-reachability-queries/solution.py) | [brute.py](cses/advanced-techniques-reachability-queries/brute.py), [test_solution.py](cses/advanced-techniques-reachability-queries/test_solution.py) | SCCs and reverse-topological propagation of integer reachability bitsets. SCC construction is `O(n+m)`; dense propagation uses bitset word work and queries are `O(1)`. Condensed-DAG propagation proves all and only reachable components. Test cycles, disconnected nodes, self-queries, duplicates, invalid labels, and random graphs against DFS. |
| [Best Position for a Service Centre](leetcode/1515-best-position-for-a-service-centre/notes.md) | [LeetCode 1515](https://leetcode.com/problems/best-position-for-a-service-centre/) | [solution.py](leetcode/1515-best-position-for-a-service-centre/solution.py) | [brute.py](leetcode/1515-best-position-for-a-service-centre/brute.py), [test_solution.py](leetcode/1515-best-position-for-a-service-centre/test_solution.py) | Weiszfeld-style iteration performs `O(n)` work per step; convergence cost depends on tolerance. The convex Euclidean-distance objective and inverse-distance update support the geometric-median result. Test one point, coincident/collinear points, symmetric layouts, translation invariance, and `1e-5` accuracy. |
| [Count Number of Possible Root Nodes](leetcode/2581-count-number-of-possible-root-nodes/notes.md) | [LeetCode 2581](https://leetcode.com/problems/count-number-of-possible-root-nodes/) | [solution.py](leetcode/2581-count-number-of-possible-root-nodes/solution.py) | [brute.py](leetcode/2581-count-number-of-possible-root-nodes/brute.py), [test_solution.py](leetcode/2581-count-number-of-possible-root-nodes/test_solution.py) | Count from root `0`, then reroot with `+1/-1` across each tree edge in `O(n+m)` time and `O(n+m)` space. Reversing an edge changes exactly that edge's guessed direction. Test empty/all guesses, chains, stars, and randomized trees against independent root counting. |
| [Greedy Shopping](codeforces/1439c-greedy-shopping/notes.md) | [Codeforces 1439C](https://codeforces.com/problemset/problem/1439C) | [solution.py](codeforces/1439c-greedy-shopping/solution.py) | [brute.py](codeforces/1439c-greedy-shopping/brute.py), [test_solution.py](codeforces/1439c-greedy-shopping/test_solution.py) | Lazy segment tree range-chmin, minimum, maximum, and sum: `O(n)` build, amortized `O(log n)` updates/purchases, `O(n)` space. Skip or consume each interval only according to the remaining budget. Test zero budget, equal prices, ineffective updates, and randomized differential cases. |
| [Dynamic Connectivity](cses/advanced-techniques-dynamic-connectivity/notes.md) | [CSES 2133](https://cses.fi/problemset/task/2133) | [solution.py](cses/advanced-techniques-dynamic-connectivity/solution.py) | [brute.py](cses/advanced-techniques-dynamic-connectivity/brute.py), [test_solution.py](cses/advanced-techniques-dynamic-connectivity/test_solution.py) | Segment edges by lifetime and traverse the segment tree with rollback DSU. Edge-segment unions use rollback-friendly DSU; storage is `O(n+m log T)`. Each state contains exactly the edges covering that timeline position. Test repeated add/delete, bridges, self-loops, isolated vertices, and random timelines against rebuilding DSU. |
| [Joint Jog Jam](kattis/joint-jog-jam/notes.md) | [Kattis Joint Jog Jam](https://open.kattis.com/problems/jointjogjam) | [solution.py](kattis/joint-jog-jam/solution.py) | [test_solution.py](kattis/joint-jog-jam/test_solution.py) | `O(1)` time and space: relative position is affine in normalized time, so squared separation is a convex quadratic and its maximum is at an interval endpoint. Test stationary/identical motion, coincident endpoints, and perpendicular or crossing routes. |

## Auxiliary Topics

Auxiliary work explores transferable methods but does not change the core
solved-status evidence. It is available for focused study, without being
presented as an achievement count:

- **AI:** [adversarial robustness](ai/adversarial-neural-network/notes.md),
  [MLP from scratch](ai/mlp-from-scratch-xor/notes.md),
  [tiny transformer](ai/tiny-transformer-copy-task/notes.md), and the
  [AI directory](ai/) for models, optimization, and robust-learning labs.
- **Geometry:** [convex hull](geometry/convex-hull-monotonic-chain/notes.md),
  [half-plane intersection](geometry/half-plane-intersection/notes.md), and
  [minimum enclosing circle](geometry/minimum-enclosing-circle/notes.md).
- **Physics:** [double-pendulum RK4](physics/double-pendulum-rk4/notes.md),
  [Lorenz system](physics/lorenz-system-chaos/notes.md),
  [Poisson solver](physics/1d-poisson-implicit/notes.md), and
  [N-body integration](physics/nbody-symplectic-mini-project/notes.md).
- **Other labs:** [control](control/),
  [crypto](crypto/), [Kaggle experiments](kaggle/),
  [probability](probability/), [patterns](patterns/), and
  [experiments](experiments/).

Auxiliary status and validation are track-specific; they are excluded from the
core algorithm totals in the [tracker](tracker.md) and dashboard below.

## Repository scope

- **Core track:** LeetCode Hards, contest problems, CSES, Kattis, and similarly demanding algorithm questions.
- **Auxiliary tracks:** AI, control, crypto, geometry, physics, Kaggle, and experiments. They develop transferable skills, but their output does not use the same difficulty or verification standard as a competitive-programming solution.
- **Future split:** if an auxiliary track develops a full project or independent community, move it to a separate repository rather than using it to inflate the core dashboard.

## Architecture

This repository is an evidence loop for independent problem solving, not a single application. External statements enter problem notes; candidate solutions are checked against simpler references and tests; only documented evidence advances tracker status. CI checks the local tests and generated-tracker artifacts.

Copied statements, constraints, and ratings are untrusted until checked against
their source. The core workflow does not call a model, tool, or third-party API.

Source: [`docs/architecture.mmd`](docs/architecture.mmd).

```mermaid
flowchart LR
    subgraph untrusted["UNTRUSTED INPUTS"]
        statements["Copied problem statements,<br/>constraints, ratings"]
    end
    subgraph repo["Repository working tree"]
        tracker["tracker.md: evidence-backed status"]
        notes["Problem folder: notes.md"]
        brute["brute.py or simple reference"]
        candidate["Candidate solution<br/>(unverified until checked)"]
        tests["Unit and randomized stress tests"]
        proof["Correctness argument"]
        resolve["Independent re-solve"]
        status["Attempted, Solved, or Re-solved"]
        dashboard["generate_dashboard.py"]
        readme["README progress dashboard"]
        statements -->|"verify and record"| notes
        tracker --> notes
        notes --> brute
        notes --> candidate
        brute --> tests
        candidate --> tests
        notes --> proof
        tests --> resolve
        proof --> status
        resolve --> status
        status --> tracker
        tracker --> dashboard
        dashboard --> readme
    end
    subgraph ci["GitHub Actions boundary"]
        checks["Tests, lint, and tracker/dashboard freshness checks"]
    end
    tests --> checks
    tracker --> checks
    dashboard --> checks
```

### Deliberately Not Built

- **A universal correctness oracle:** brute-force references and randomized
  comparisons are useful for bounded inputs, but they do not prove every case.
  Correctness arguments and independent re-solves remain part of the process.
- **A progress or skill score:** solve totals record the tracker contract, not
  external acceptance, speed improvement, or general algorithm mastery.
- **Automatic ingestion of problem statements or ratings:** platform content
  changes; copied constraints must be checked and recorded rather than trusted.

### How This Fails

| Failure mode | Detection | What happens next |
|---|---|---|
| A copied statement, constraint, or rating is stale or misread. | Re-check the original source during Phase 1; the repository does not validate external pages automatically. | Correct the note and tracker evidence before implementation; leave the problem attempted if constraints remain uncertain. |
| The candidate solution violates an invariant or edge case. | Randomized comparison with the simpler reference and focused tests expose a mismatch when covered. | Minimize the failing case, revisit the plan and proof, then rerun the tests; do not advance status on a failure. |
| The brute-force reference shares the candidate's mistaken assumption. | Manually verify small cases and compare the reasoning with the written contract; this is a human review, not an independent oracle. | Repair or replace the reference and add a discriminating regression case before trusting the differential result. |
| Tracker or generated dashboard content drifts. | CI checks tracker and dashboard freshness; generated output can be regenerated from the tracker. | Regenerate and review the diff; a freshness check does not attest that manual tracker evidence is true. |
| A later independent re-solve cannot reproduce the solution. | The scheduled one-week, one-month, or three-month re-solve exposes the gap. | Return the status to `Attempted`, revisit the pattern, and restart the review schedule. |

### Decision Records

- [ADR-001: Separate core and auxiliary tracks](docs/adr/ADR-001-core-and-auxiliary-tracks.md)
- [ADR-002: Require evidence for solved status](docs/adr/ADR-002-evidence-based-solved-status.md)
- [ADR-003: Keep progress claims descriptive, not predictive](docs/adr/ADR-003-no-skill-score.md)

## Limitations and Non-Goals

- This is a study repository, not a reusable algorithm service or a promise that every included solution is optimal.
- Problem statements, ratings, and platform behavior are external inputs and may change; candidate lists are not guaranteed current.
- Tracker status records the repository's stated evidence criteria. It does not claim acceptance by an external judge or independently measured improvement.
- Auxiliary experiments use their own scope and evidence standards and are excluded from the core algorithm dashboard.

## Security

See [SECURITY.md](SECURITY.md) for private vulnerability reporting and [the threat model](docs/threat-model.md) for repository-specific risks and current controls.
See the [evidence ledger](docs/EVIDENCE.md) for claim-to-evidence links and the latest local verification status.

### Security Checks

| Attack or probe | Expected defense | Result |
|---|---|---|
| Malformed tracker rows or status values | Reject invalid records rather than generate a misleading dashboard. | Covered by [`scripts/test_generate_dashboard.py`](scripts/test_generate_dashboard.py); local tests are part of the repository suite. |
| Prompt injection or tool-argument tampering | Not applicable: this repository has no model or tool runtime. | No LLM-specific defense is claimed. |
| Secret-like values in repository history | Scan commits in CI with Gitleaks. | Workflow configured; see the linked [Security run history](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/security.yml) for remote status. |
| Vulnerable locked dependencies | Audit the hash-pinned development requirements in CI. | Local audit status is recorded in the evidence ledger; see the linked [Security run history](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/security.yml) for remote status. |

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

**Four-week tooling freeze:** do not add new infrastructure, workflows, trackers, benchmarks, or badges during the next month. The evidence-ledger generator and its scheduled status refresh are the one scoped exception; otherwise, tooling work remains limited to correcting a failing existing check or measuring independent solves.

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

Use Python 3.12–3.14, GNU Make, and uv. Run `make setup` to create `.venv`
from the hash-locked development requirements, then `make test` and
`make lint`. For manual setup and optional AI/Kaggle dependencies, see
[`CONTRIBUTING.md`](CONTRIBUTING.md). Start with the LeetCode 4 folder: read
the problem, implement brute force, then compare the optimized solution
against randomized tests. The canonical LeetCode 4 solution and notes are
linked from this repository's LeetCode 4 folder and maintained in
[median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya).
That focused repository contains the deeper median-specific contract and
variant analysis; this repository shows how it fits within the broader
Pólya-style problem-solving workflow. For an offline deterministic
demonstration of the median study, run `make demo`.

## Lessons Learned / Trade-offs

- I initially deferred issue and pull-request templates during a tooling freeze.
  When the freeze ended, I restored them rather than letting contribution
  guidance remain weaker than the code evidence it reviews.
- A solution is a learning claim, not just code: proof, a simpler reference,
  stress tests, and an independent later re-solve are deliberately required.
- A narrow, well-understood queue costs less than a large collection of
  shallow attempts; auxiliary projects are kept out of the algorithm totals.
- The tooling freeze favors improving existing checks and solving problems
  over adding process. Issue and pull-request templates now provide a small
  evidence and risk checklist rather than expanding review process.

See [Engineering Principles](docs/engineering-principles.md) and
[Principles](docs/PRINCIPLES.md) for the review and release standards,
[ROADMAP.md](ROADMAP.md) for milestones, and
[CHANGELOG.md](CHANGELOG.md) for unreleased changes.

## Related Projects

- [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) is the deeper focused study of one problem from this repository's broader Pólya workflow. It applies contract-first reasoning to median and order-statistic variants.
- [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience) is a separate public proof of concept for explicit contracts at an LLM API boundary.
- [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai) consumes the portfolio's reasoning and contract habits for bounded agent-system reliability evidence.

## References

- G. Pólya, *How to Solve It* (1945).
- LeetCode, Project Euler, Kattis, Codeforces, AtCoder, CSES, Kaggle.

## How this repository connects to the wider research portfolio

This repository is the broad Pólya-inspired problem-solving track. The focused [Median Variants Through Pólya's Method](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) repository is the deeper canonical study for the median-of-two-sorted-arrays problem, including its partition derivation, variants, traces, and differential tests. This repository remains the broader workflow and problem tracker; the focused repository avoids duplicating the full analysis.

[Research Prerequisites](https://github.com/Hrithikesh-Computer/research-prerequisites) supplies complementary practices for evidence appraisal, reproducibility, and research logging. The relationship is methodological, not a package dependency.

For the maintained cross-repository catalog and relationship contract, see the [ecosystem integration guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/ECOSYSTEM_INTEGRATION.md).

## Citing this work

If you use this repository in research, teaching, or engineering work, cite the software. GitHub can render the citation metadata from [CITATION.cff](CITATION.cff).

**BibTeX (repository version):**

```bibtex
@software{nimje_hard_problems_polya,
  author  = {Ritikesh Nimje},
  title   = {Hard Problems, Polya's Way},
  url     = {https://github.com/Hrithikesh-Computer/hard-problems-polya},
  version = {1.0.0}
}
```

No DOI is claimed for the moving repository branch. Cite a DOI-bearing archived release when one is available. This practice repository should not be interpreted as a peer-reviewed research publication.

## Portfolio presentation

Public-facing portfolio copy follows the [canonical brand system](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/blob/main/docs/BRAND_SYSTEM.md). Repository-specific technical terminology, evidence boundaries, and operating instructions remain authoritative here.


## Verified technical note

See [evidence-led-problem-solving.md](docs/engineering-notes/evidence-led-problem-solving.md) for the inspected architecture, test evidence, failure modes, and measurement boundaries.