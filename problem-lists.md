# Candidate Problem Lists

These are historical candidates, not a verified current queue. Platform pages
were unavailable during the latest rating check; verify difficulty and links
before choosing a problem. The README's next-ten queue is deferred until that
check can be completed.

## LeetCode (Hard)

**Arrays, strings, hashing, windows:** 41 First Missing Positive; 42 Trapping
Rain Water; 76 Minimum Window Substring; 239 Sliding Window Maximum; 149 Max
Points on a Line.

**Binary search and divide and conquer:** 4 Median of Two Sorted Arrays; 410
Split Array Largest Sum; 315 Count of Smaller Numbers After Self; 493 Reverse
Pairs; 327 Count of Range Sum.

**Stacks, heaps, design:** 84 Largest Rectangle in Histogram; 85 Maximal
Rectangle; 218 The Skyline Problem; 295 Find Median from Data Stream; 23 Merge
k Sorted Lists; 25 Reverse Nodes in k-Group; 460 LFU Cache.

**Dynamic programming:** 10 Regular Expression Matching; 44 Wildcard Matching;
32 Longest Valid Parentheses; 132 Palindrome Partitioning II; 174 Dungeon
Game; 188 Best Time to Buy and Sell Stock IV; 312 Burst Balloons; 887 Super
Egg Drop; 1235 Maximum Profit in Job Scheduling.

**Backtracking and search:** 37 Sudoku Solver; 51 N-Queens; 140 Word Break II;
301 Remove Invalid Parentheses; 212 Word Search II.

**Graphs and trees:** 124 Binary Tree Maximum Path Sum; 126 Word Ladder II; 297
Serialize and Deserialize Binary Tree; 329 Longest Increasing Path in a Matrix;
332 Reconstruct Itinerary; 685 Redundant Connection II.

Also attempt weekly contest Q4 problems after the contest ends.

## Project Euler

Choose archive problems by difficulty and topic. Early problems (roughly up to
#300) may have inflated ratings; judge by your own experience.

- Pell / Diophantine equations: #66, #100, #108, #110.
- Combinatorial counting and DP: #114, #115, #116, #117.
- Number theory: problems tagged with totient, multiplicative functions, or
  sieves.
- Probability and expected value: problems with "expected" in the title.
- Geometry / lattice points: e.g. #233.

Do not publish solutions or derive-and-code write-ups beyond Problem #100.
Public folders, notes, source code, tests, and generated dashboards must not
expose an implementation for a problem above #100.

## Kattis (candidate difficulty 7.0+)

Filter the problem list by difficulty and sort descending. Candidate topics:
max flow / matching, convex hull and geometry, suffix structures, heavy DP,
number theory, and segment trees. Solve in the contest language and account for
strict time limits and stdin/stdout requirements.

## Codeforces (candidate rating 1900+)

Start around ratings 1900–2200, then 2200–2500. Prefer Div. 1 C/D and Div. 2
E/F. After solving, compare the approach with the editorial.

## AtCoder and CSES

- AtCoder: ABC F/G problems, then ARC B/C.
- CSES: Advanced Techniques, hard Sorting and Searching cases, Range Queries,
  Graph Algorithms (flows), and Mathematics.

## Kaggle

Choose Featured or Research competitions (past ones are fine). Historical
examples: M5 Forecasting, Jane Street Market Prediction, Google Landmark
Recognition, and AI Mathematical Olympiad.

Use the four phases to document the target and metric, build a simple baseline,
validate against the actual split, and finish with error analysis.

## Geometry and physics computation

Geometry study order: dot and cross products, orientation and signed area,
segment intersection and point-in-polygon, convex hull and rotating calipers,
sweep line, closest pair, half-plane intersection, minimum enclosing circle,
then circle intersections and tangents.

Historical geometry problem candidates:

- LeetCode: 587 Erect the Fence; 1924 Erect the Fence II; 850 Rectangle Area
  II; 391 Perfect Rectangle; 218 The Skyline Problem; 149 Max Points on a Line;
  1610 Maximum Number of Visible Points; 1453 Maximum Number of Darts Inside of
  a Circular Dartboard; 1515 Best Position for a Service Centre; 335 Self
  Crossing.
- CSES: Point Location Test, Line Segment Intersection, Polygon Area, Point in
  Polygon, Polygon Lattice Points, Minimum Euclidean Distance, Convex Hull,
  Maximum Manhattan Distances, Intersection Points.
- Kattis: convex hull, closest pair, polygon area, point in polygon, then
  difficulty 7.0+ geometry problems.
- Codeforces / AtCoder: geometry-tagged problems around rating 1900+.

For integer geometry, prefer exact predicates such as cross-product signs.
When floating point is necessary, use a consistent tolerance and test
collinear, duplicate, one-point, zero-area, and touching cases.

Physics computation study order: event-based simulation; ODE methods (Euler,
RK4, symplectic / velocity Verlet); N-body and orbits; finite-difference PDEs;
Monte Carlo; optics and ray intersections; fields and forces.

Historical physics reference problems include LeetCode 735 Asteroid Collision,
2751 Robot Collisions, 1503 Last Moment Before All Ants Fall Out of a Plank,
and 407 Trapping Rain Water II. Historical Kaggle examples include Google
Brain Ventilator Pressure Prediction, Higgs Boson ML Challenge, TrackML
Particle Tracking, LANL Earthquake Prediction, and Predicting Molecular
Properties.

Possible mini-projects: bouncing balls with exact collision times; compare
Euler, RK4, and Verlet on a double pendulum; symplectic N-body simulation;
explicit versus implicit 1D heat equation; 2D Ising model; ray tracer for
circles and mirrors. Validate with dimensional analysis, conservation laws,
symmetry, limiting cases, convergence, or analytic solutions.
