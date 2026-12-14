# Best Position for a Service Centre

- Platform / link: LeetCode 1515 / https://leetcode.com/problems/best-position-for-a-service-centre/
- Difficulty (site rating): Hard
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Find a geometric median of a point set.

## Use-Case Story

A delivery service is choosing one depot for customers at known map coordinates. It wants to minimize the total straight-line distance customers travel to the depot.

## Problem Statement

- **Inputs / data:** Integer 2D customer positions.
- **Required result / objective:** A point minimizing the sum of Euclidean distances to weighted customer coordinates.
- **Constraints / evaluation criteria:** Return a centre within the required numerical tolerance.

## 1. Understand

- Unknown: A point minimizing the sum of Euclidean distances to weighted customer coordinates.
- Given / data: Integer 2D customer positions.
- Condition / constraints: Return a centre within the required numerical tolerance.
- In my own words: Find a geometric median of a point set.
- Small example worked by hand:
- Edge cases: Coincident points, collinear points, one/two points, symmetric layouts.

### Connection to Median of Two Sorted Arrays

Both problems involve a notion of a median, but they are not solved the same way.
The sorted-array problem uses a binary-search partition to find the ordinary
1D median efficiently. A 1D median minimizes the sum of absolute distances.
Here, the objective is the sum of 2D Euclidean distances, so the answer is the
geometric median; sorting x- and y-coordinates and taking their medians does
not generally minimize that objective. The coordinates are coupled by
`sqrt(dx^2 + dy^2)`.

If this problem instead minimized the sum of Manhattan distances
(`|dx| + |dy|`), x and y could be optimized independently: choose a median x
coordinate and a median y coordinate. For the stated Euclidean-distance
objective, use a geometric-median method such as Weiszfeld iteration.

### Problem-by-Problem Learning Path

Work through these in order. Each problem changes one important part of the
input or objective, so the connection stays visible:

| Step | Problem | What changes / constraint | Main idea to carry forward |
|---|---|---|---|
| 0 | [LeetCode 88: Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Merge two sorted arrays in-place into a destination array with enough spare capacity. | Establishes the linear merge baseline used by a straightforward solution to find a median. |
| 1 | [LeetCode 215: Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Find a requested rank in an unsorted array instead of merging sorted inputs. | A median is a particular order statistic; compare sorting, heaps, and selection. |
| 2 | [LeetCode 4: Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Two already-sorted arrays; find the middle value(s) in `O(log(min(m, n)))`. | Binary-search a valid partition to find an order statistic without fully merging. |
| 3 | [LeetCode 462: Minimum Moves to Equal Array Elements II](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/) | One unsorted 1D array; choose one integer target and minimize the total number of `+1`/`-1` moves. | The cost is `sum(|xi - x|)`. A median minimizes total absolute distance. |
| 4 | [LeetCode 296: Best Meeting Point](https://leetcode.com/problems/best-meeting-point/) | A 2D grid with homes; choose one grid location and minimize total Manhattan distance. | Manhattan cost separates into row and column costs, so choose a median for each coordinate. |
| 5 | [LeetCode 973: K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Rank 2D points by Euclidean distance to a fixed origin. | Practice Euclidean distance before the centre itself becomes the unknown. |
| 6 | [LeetCode 1515: Best Position for a Service Centre](https://leetcode.com/problems/best-position-for-a-service-centre/) | Up to 50 2D customer positions with coordinates from 0 to 100; the centre can be anywhere in the plane and the objective is Euclidean distance, within `1e-5`. | The cost is `sum(sqrt((xi - x)^2 + (yi - y)^2))`; x and y no longer separate. Find the geometric median numerically, for example with Weiszfeld iteration. |
| 7 | [LeetCode 317: Shortest Distance from All Buildings](https://leetcode.com/problems/shortest-distance-from-all-buildings/) | Choose empty land in a grid with buildings and obstacles; distance is the length of a valid grid path. | A related extension where obstacles change the metric; use graph search rather than a geometric median. |

Optional detour after LeetCode 462: [LeetCode 1478: Allocate Mailboxes](https://leetcode.com/problems/allocate-mailboxes/) changes the one-centre 1D problem into `k` centres. A median still gives the best location for one group of houses, but choosing the groups requires dynamic programming. This adds a multiple-centre constraint without changing from absolute distance.

The key transition is from LeetCode 296 through 973 to 1515: move from Manhattan distance, to Euclidean distance from a fixed point, to choosing the Euclidean centre itself. LeetCode 317 is a follow-up metric variant, not a step in the same algorithmic solution.

### Additional Related Problems

| Problem | New constraint or idea |
|---|---|
| [LeetCode 1685: Sum of Absolute Differences in a Sorted Array](https://leetcode.com/problems/sum-of-absolute-differences-in-a-sorted-array/) | Compute the sum of absolute distances at every sorted candidate using prefix sums. |
| [LeetCode 2033: Minimum Operations to Make a Uni-Value Grid](https://leetcode.com/problems/minimum-operations-to-make-a-uni-value-grid/) | A step-size constraint restricts which targets are reachable; after checking feasibility, use a median of transformed values. |
| [LeetCode 2448: Minimum Cost to Make Array Equal](https://leetcode.com/problems/minimum-cost-to-make-array-equal/) | Per-position costs act as weights, changing the ordinary median to a weighted median. |
| [LeetCode 295: Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Maintain a median as values are inserted, typically with two heaps. |
| [LeetCode 480: Sliding Window Median](https://leetcode.com/problems/sliding-window-median/) | Maintain a median while values both enter and leave a fixed-size window. |
| [LeetCode 2488: Count Subarrays With Median K](https://leetcode.com/problems/count-subarrays-with-median-k/) | Count subarrays whose order statistic is a specified value, using transformed balances. |
| [LeetCode 1030: Matrix Cells in Distance Order](https://leetcode.com/problems/matrix-cells-in-distance-order/) | Rank grid locations by Manhattan distance from a fixed centre. |
| [LeetCode 1266: Minimum Time Visiting All Points](https://leetcode.com/problems/minimum-time-visiting-all-points/) | Compare geometric metrics; one move can change both coordinates, giving Chebyshev distance. |
| [LeetCode 1779: Find Nearest Point That Has Same X or Y Coordinate](https://leetcode.com/problems/find-nearest-point-that-has-same-x-or-y-coordinate/) | Minimize Manhattan distance subject to a coordinate-matching eligibility rule. |
| [LeetCode 1769: Minimum Number of Operations to Move All Balls to Each Box](https://leetcode.com/problems/minimum-number-of-operations-to-move-all-balls-to-each-box/) | Compute 1D distance sums for every destination using prefix counts. |
| [LeetCode 2463: Minimum Total Distance Traveled](https://leetcode.com/problems/minimum-total-distance-traveled/) | Assign robots to capacity-limited factories while minimizing total 1D distance. |
| [LeetCode 324: Wiggle Sort II](https://leetcode.com/problems/wiggle-sort-ii/) | Use median selection and partitioning to rearrange values around an order statistic. |
| [LeetCode 834: Sum of Distances in Tree](https://leetcode.com/problems/sum-of-distances-in-tree/) | Use tree distance instead of geometric distance and compute costs for every possible centre by rerooting. |
| [LeetCode 310: Minimum Height Trees](https://leetcode.com/problems/minimum-height-trees/) | Contrast minimizing the sum of distances with minimizing the maximum distance to a node. |

### Related Problems

- [LeetCode 4: Median of Two Sorted Arrays](../0004-median-of-two-sorted-arrays/notes.md) — the order-statistic foundation for finding a 1D median.
- [LeetCode 88: Merge Sorted Array](../0088-merge-sorted-array/notes.md) — the simple sorted-array merge baseline.
- [LeetCode 215: Kth Largest Element in an Array](../0215-kth-largest-element-in-an-array/notes.md) — selection of a general order statistic.
- [LeetCode 1685: Sum of Absolute Differences in a Sorted Array](../1685-sum-of-absolute-differences-in-a-sorted-array/notes.md) — evaluates 1D absolute-distance sums efficiently.
- [LeetCode 2033: Minimum Operations to Make a Uni-Value Grid](../2033-minimum-operations-to-make-a-uni-value-grid/notes.md) — adds a discrete reachability constraint to a median choice.
- [LeetCode 2448: Minimum Cost to Make Array Equal](../2448-minimum-cost-to-make-array-equal/notes.md) — extends the median to weighted absolute distances.
- [LeetCode 295: Find Median from Data Stream](../0295-find-median-from-data-stream/notes.md) — maintains an ordinary median online.
- [LeetCode 480: Sliding Window Median](../0480-sliding-window-median/notes.md) — maintains medians in a moving window.
- [LeetCode 2488: Count Subarrays With Median K](../2488-count-subarrays-with-median-k/notes.md) — counts median-constrained subarrays.
- [LeetCode 1030: Matrix Cells in Distance Order](../1030-matrix-cells-in-distance-order/notes.md) — orders locations by Manhattan distance from a fixed point.
- [LeetCode 1266: Minimum Time Visiting All Points](../1266-minimum-time-visiting-all-points/notes.md) — a Chebyshev-distance contrast.
- [LeetCode 1779: Find Nearest Point That Has Same X or Y Coordinate](../1779-find-nearest-point-that-has-same-x-or-y-coordinate/notes.md) — Manhattan distance with candidate constraints.
- [LeetCode 1769: Minimum Number of Operations to Move All Balls to Each Box](../1769-minimum-number-of-operations-to-move-all-balls-to-each-box/notes.md) — distance sums to all 1D candidate destinations.
- [LeetCode 2463: Minimum Total Distance Traveled](../2463-minimum-total-distance-traveled/notes.md) — capacity-constrained facility assignment on a line.
- [LeetCode 324: Wiggle Sort II](../0324-wiggle-sort-ii/notes.md) — median selection followed by in-place partitioning.
- [LeetCode 834: Sum of Distances in Tree](../0834-sum-of-distances-in-tree/notes.md) — minimizes sum-distance over tree vertices using rerooting.
- [LeetCode 310: Minimum Height Trees](../0310-minimum-height-trees/notes.md) — tree centres minimize maximum distance, not total distance.
- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — a 1D median minimizes total absolute distance.
- [LeetCode 296: Best Meeting Point](../0296-best-meeting-point/notes.md) — coordinate-wise medians minimize 2D Manhattan distance.
- [LeetCode 973: K Closest Points to Origin](../0973-k-closest-points-to-origin/notes.md) — Euclidean distance to a fixed centre.
- [LeetCode 1478: Allocate Mailboxes](../1478-allocate-mailboxes/notes.md) — extends median-based 1D costs to multiple centres.
- [LeetCode 317: Shortest Distance from All Buildings](../0317-shortest-distance-from-all-buildings/notes.md) — a grid-distance variant with obstacles.

## 2. Plan

- Seen this or part of it before?
- Related problem I already solved:
- Simplest special case: One point; answer is exactly that point.
- Brute force: Grid search or repeated all-pair candidate evaluation.
- Key insight: The sorted-array median method applies to 1D absolute distance, not directly to 2D Euclidean distance; approximate the geometric median instead.

## 2b. Geometry / Physics Setup

- Coordinate system: 2D Cartesian in problem units.
- Model: Customers are fixed weighted (or unit-weight) points; centre is unconstrained.
- Degenerate cases: Coincident locations, collinear layouts.
- Integer or floating point? Floating point; use 1e-7 tolerance and avoid ties at precision limits.
- Checks: Translation/rotation invariance, symmetry, known small cases, convergence as step halves.

## 3. Carry Out

- Algorithm steps:
- Why it is correct:
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed?
- Time / space complexity:
- Alternative solutions: Gradient descent, Weiszfeld iteration, ternary search over dimensions.
- Key insight in ONE sentence:
- Re-solve dates: +1 week / +1 month / +3 months
