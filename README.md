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

A problem is `Verified` only after all of the following:

1. The core solution is implemented independently, with no copied editorial or untested pasted code.
2. The public contract is documented, including input bounds and output convention.
3. Deterministic edge cases and randomized differential or stress tests pass where applicable.
4. A one-week independent re-solve succeeds without reading the solution or notes.
5. The work is recorded in `tracker.md` and reviewed with a key insight and missed assumption.

`Implemented` is not a solved claim. It means code exists and the verification backlog remains open.

> Ratings change over time and differ by site. Check the current rating before adding a problem to `tracker.md`. Problem numbers below are starting points to verify, not guarantees.

## 1. What Counts as Difficult

| Platform | Filter |
|---|---|
| LeetCode | Difficulty = **Hard** (and contest Q4) |
| Project Euler | Difficulty rating **40%+**; sort by difficulty in the archive. Early problems (roughly up to #300) may have inflated ratings, so use your judgment. |
| Kattis | Difficulty **7.0+** |
| Codeforces | Problem rating **1900+** |
| AtCoder | ABC problems F/G, ARC B and above |
| CSES | Advanced Techniques and later sections |
| Kaggle | Featured / Research competitions with large leaderboards; not Getting Started |
| Geometry / physics | Requires exact predicates, sweep lines, or numerical methods with error analysis (see section 6.7). |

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
│   ├── notes.md
│   ├── solution.py
│   └── brute.py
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

## 6. Curated Problem Lists

Work through each list in order. Verify current ratings and record status in `tracker.md`.

### 6.1 LeetCode (Hard)

**Arrays, strings, hashing, windows:** 41 First Missing Positive; 42 Trapping Rain Water; 76 Minimum Window Substring; 239 Sliding Window Maximum; 149 Max Points on a Line.

**Binary search and divide and conquer:** 4 Median of Two Sorted Arrays; 410 Split Array Largest Sum; 315 Count of Smaller Numbers After Self; 493 Reverse Pairs; 327 Count of Range Sum.

**Stacks, heaps, design:** 84 Largest Rectangle in Histogram; 85 Maximal Rectangle; 218 The Skyline Problem; 295 Find Median from Data Stream; 23 Merge k Sorted Lists; 25 Reverse Nodes in k-Group; 460 LFU Cache.

**Dynamic programming:** 10 Regular Expression Matching; 44 Wildcard Matching; 32 Longest Valid Parentheses; 132 Palindrome Partitioning II; 174 Dungeon Game; 188 Best Time to Buy and Sell Stock IV; 312 Burst Balloons; 887 Super Egg Drop; 1235 Maximum Profit in Job Scheduling.

**Backtracking and search:** 37 Sudoku Solver; 51 N-Queens; 140 Word Break II; 301 Remove Invalid Parentheses; 212 Word Search II.

**Graphs and trees:** 124 Binary Tree Maximum Path Sum; 126 Word Ladder II; 297 Serialize and Deserialize Binary Tree; 329 Longest Increasing Path in a Matrix; 332 Reconstruct Itinerary; 685 Redundant Connection II.

Also attempt every weekly contest Q4 you can, after the contest ends.

### 6.2 Project Euler (rating 40%+)

Choose archive problems by difficulty and topic. Early problems (roughly up to #300) can have inflated ratings; judge by your own experience too.

- Pell / Diophantine equations: #66, #100, #108, #110.
- Combinatorial counting and DP: #114, #115, #116, #117.
- Number theory: choose problems tagged with totient, multiplicative functions, or sieves.
- Probability and expected value: choose problems with “expected” in the title.
- Geometry / lattice points: e.g. #233.

Do not publish solutions or derive-and-code write-ups beyond Problem #100. Project Euler's rules prohibit posting solutions beyond the first hundred problems. Repository tracking may list a problem privately or defer it, but public folders, notes, source code, tests, and generated dashboards must not expose an implementation for a problem above #100.

### 6.3 Kattis (difficulty 7.0+)

Filter the problem list by difficulty and sort descending. Target one topic per week: max flow / matching, convex hull and geometry, suffix structures, heavy DP, number theory, or segment trees. Solve in your contest language and mind strict time limits and stdin/stdout format.

### 6.4 Codeforces (rating 1900+)

Start with ratings 1900–2200, then 2200–2500. Prefer Div. 1 C/D and Div. 2 E/F. After solving, read the editorial even if you solved it and compare approaches (Phase 4).

### 6.5 AtCoder and CSES

- AtCoder: ABC F/G problems, then ARC B/C.
- CSES: Advanced Techniques, hard Sorting and Searching cases, Range Queries, Graph Algorithms (flows), and Mathematics.

### 6.6 Kaggle (hard)

Choose Featured or Research competitions (past ones are fine). Examples: M5 Forecasting, Jane Street Market Prediction, Google Landmark Recognition, AI Mathematical Olympiad.

Pólya mapping:
1. **Understand:** target, metric, data dictionary, leakage risks, train/test split logic.
2. **Plan:** simple baseline first; review top public notebooks and similar past competitions.
3. **Carry out:** reliable cross-validation that matches the test split, then iterate.
4. **Look back:** error analysis, read top solution write-ups, document what mattered.

### 6.7 Geometry and Physics Computation Track

Two halves, with different skills: computational geometry (exact reasoning with points, lines, polygons, circles) and physics computation (model a physical system, then solve it numerically).

#### A. Geometry: learn in this order

1. Primitives: dot product, cross product, orientation test, signed area, point-segment distance.
2. Segment intersection, point in polygon, polygon area, Pick's theorem.
3. Convex hull (monotone chain), rotating calipers.
4. Sweep line (events sorted by x, balanced structure for the active set).
5. Closest pair of points, half-plane intersection, minimum enclosing circle.
6. Circle problems: intersections, tangents, union area.

LeetCode geometry-heavy problems: 587 Erect the Fence; 1924 Erect the Fence II; 850 Rectangle Area II; 391 Perfect Rectangle; 218 The Skyline Problem; 149 Max Points on a Line; 1610 Maximum Number of Visible Points; 1453 Maximum Number of Darts Inside of a Circular Dartboard; 1515 Best Position for a Service Centre; 335 Self Crossing.

CSES Geometry: Point Location Test, Line Segment Intersection, Polygon Area, Point in Polygon, Polygon Lattice Points, Minimum Euclidean Distance, Convex Hull, Maximum Manhattan Distances, Intersection Points.

Kattis: filter by geometry; target convex hull, closest pair, polygon area, point in polygon, then 7.0+ geometry problems. Codeforces / AtCoder: filter by geometry tag and rating 1900+.

Project Euler examples above #100 are not to be implemented or published in this repository. For geometry practice before that boundary, use non-Euler sources or problems whose solutions may be published publicly.

#### B. Physics computation: learn in this order

1. Event-based simulation: elastic collisions, bouncing balls, billiards (compute next collision time, jump to it, repeat).
2. ODE integration: Euler vs RK4 vs symplectic (velocity Verlet); projectile with drag, pendulum, spring-mass.
3. N-body and orbits: gravitational simulation, energy drift, step-size choice.
4. PDEs by finite differences: 1D heat equation, 1D wave equation, 2D Poisson/Laplace.
5. Monte Carlo: random walks, estimating areas and integrals, Ising model.
6. Optics and ray problems: reflection, refraction (Snell's law), ray-circle and ray-segment intersection.
7. Fields and forces: Coulomb/gravity superposition, Lorentz force on a charged particle.

Physics reference problems: LeetCode 735 Asteroid Collision, 2751 Robot Collisions, 1503 Last Moment Before All Ants Fall Out of a Plank (ghost-ants trick), 407 Trapping Rain Water II; Kaggle Google Brain Ventilator Pressure Prediction, Higgs Boson ML Challenge, TrackML Particle Tracking, LANL Earthquake Prediction, Predicting Molecular Properties; simulation competitions such as Lux AI, Halite, Kore.

Own mini-projects (each in `physics/<name>/` with a short report): bouncing balls with exact collision times; double pendulum comparing Euler, RK4, and Verlet with energy-error plots; solar-system N-body with a symplectic integrator; 1D heat equation comparing explicit and implicit schemes and stability limit; 2D Ising model with Metropolis Monte Carlo; ray tracer for circles and mirrors with Snell's law.

**Precision rules:** Prefer integers and exact predicates (cross-product sign) over angles and slopes whenever input is integer. If floating point is necessary, use `eps` consistently (e.g. `1e-9`), compare with `abs(a-b) < eps`, and never test floats with `==`. Avoid `acos` / `atan2` near limits and subtracting nearly equal numbers. Test collinear, duplicate, one-point, zero-area, and touching-but-not-crossing cases. For physics, halve the step size when a result looks wrong; a large answer change indicates numerical error, not necessarily a modelling error.

Concrete checks: dimensional analysis; conservation of energy, momentum, angular momentum, area, or probability; symmetry under rotate/reflect/translate/scale; limiting cases; convergence when halving time step or mesh size; comparison with an analytic solution or exact brute force.

## 7. Weekly Routine

**Four-week tooling freeze:** do not add new infrastructure, workflows, trackers, benchmarks, or badges during the next month. The only tooling work allowed is correcting a failing existing check or measuring independent solves.

The primary target is one main problem completed deeply per week; a second problem is optional only if the first has passed the verification definition.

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

Tracker columns: `#`, `Platform`, `Problem`, `Rating`, `Tags`, `Started`, `Solved`, `Hint level`, `Next review`, `Status`.

## 9. Weekly Review

Create `reviews/YYYY-Www.md` with: verified solves / attempted problems; highest hint level used and why; which Pólya step was skipped or rushed; missing prerequisite technique; new patterns; repeated mistakes; evidence of any solve-time change; and next week's plan.

Also include an honest Pólya retrospective after each month:

- where the four phases changed the actual process;
- where Pólya was slower or less useful than pattern recall;
- before/after or compare-week solve times and hint levels;
- the smallest result that would disprove the claim that Pólya improved outcomes.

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
**Tracked:** 44 | **Attempted:** 44 | **Verified solved:** 0

Attempted includes solved problems.

| Platform | Tracked | Attempted | Solved | Completion |
|---|---:|---:|---:|---:|
| AI | 14 | 14 | 0 | 0% |
| AtCoder | 1 | 1 | 0 | 0% |
| Codeforces | 2 | 2 | 0 | 0% |
| Control | 1 | 1 | 0 | 0% |
| Crypto | 1 | 1 | 0 | 0% |
| CSES | 2 | 2 | 0 | 0% |
| Geometry | 3 | 3 | 0 | 0% |
| Kaggle | 9 | 9 | 0 | 0% |
| Kattis | 2 | 2 | 0 | 0% |
| LeetCode | 3 | 3 | 0 | 0% |
| Physics | 4 | 4 | 0 | 0% |
| Probability | 1 | 1 | 0 | 0% |
| Project Euler | 1 | 1 | 0 | 0% |
<!-- tracker-dashboard:end -->

This snapshot is generated from `tracker.md`; do not edit the counts by hand. Update the tracker and run `python scripts/generate_dashboard.py`. CI checks that the generated section is current.

## 12. Getting Started

Use Python 3.12, 3.13, or 3.14. Python 3.14 support is tested in addition to the existing 3.12 and 3.13 CI matrix. From the repository root, create an isolated environment and install the lightweight test and development tools:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On macOS or Linux, activate the environment with `. .venv/bin/activate` instead. Algorithm-only work does not need the AI or Kaggle libraries. To run the full repository suite or work in those tracks, install their optional dependencies:

```powershell
python -m pip install -e ".[ai,kaggle]"
```

Run the same core checks locally before opening a pull request:

```powershell
python -m compileall -q .
python -m ruff check .
python -m ruff format --check .
python scripts/generate_dashboard.py --check
python scripts/check_tracker_freshness.py
python scripts/check_euler_policy.py
python -m mypy test_support.py test_rerooting.py codeforces/1439c-greedy-shopping/solution.py leetcode/2581-count-number-of-possible-root-nodes/test_solution.py
python -m mypy scripts/benchmark_sweep.py scripts/check_benchmarks.py scripts/check_repo.py scripts/check_tracker_freshness.py scripts/generate_dashboard.py scripts/new_problem.py scripts/test_benchmark_sweep.py scripts/test_check_benchmarks.py scripts/test_check_repo.py scripts/test_check_tracker_freshness.py scripts/test_generate_dashboard.py scripts/test_new_problem.py
python -m pip check
python -m pytest --cov=. --cov-report=term-missing -q
```

The [`Python Tests` workflow](.github/workflows/python-tests.yml) runs on pushes and pull requests. `fast` checks compilation, linting, formatting, and dashboard freshness; `tests` runs the full suite on Python 3.12, 3.13, and 3.14; `heavy` runs mypy; and `dependencies` installs optional tracks, runs `pip check`, and checks the experiment benchmark. CodeQL runs separately through its own workflow.

Once setup is complete, start with the scaffolded LeetCode 4 solution: write the brute-force version, implement the optimized solution, and compare them with stress tests. Verify ratings before adding problems to `tracker.md`, and reserve a weekly review time.

Create a notes file for a new problem with:

```powershell
python scripts/new_problem.py leetcode 0042 trapping-rain-water --difficulty hard --tags "two pointers" stack --source https://leetcode.com/problems/trapping-rain-water/
```

The command refuses to overwrite an existing folder and fills the metadata fields in `TEMPLATE.md`. For algorithm problems, add `solution.py`, an independent `brute.py`, and `test_solution.py` as the solution interface becomes clear. Update `tracker.md`, then regenerate the dashboard.

## References

- G. Pólya, *How to Solve It* (1945).
- LeetCode, Project Euler, Kattis, Codeforces, AtCoder, CSES, Kaggle.
