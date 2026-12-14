# Allocate Mailboxes

- Platform / link: [LeetCode 1478](https://leetcode.com/problems/allocate-mailboxes/)
- Difficulty (site rating): Hard

## Introduction

Place a fixed number of mailboxes along a road so that the total distance from houses to their assigned mailbox is as small as possible.

## Use-Case Story

A postal service needs to place a limited number of mailboxes along a straight
road where houses are located. Each house uses one mailbox, and the service
wants to minimize the sum of the distances to the assigned mailboxes.

## Problem Statement

- **Inputs / data:** Distinct integer house positions and an integer `k`.
- **Required result / objective:** Minimum total distance from each house to one of `k` mailboxes.
- **Constraints / evaluation criteria:** House positions may be unordered; `1 <= k <= number of houses`.

## Visualized

For houses `[1, 4, 8, 10, 20]` and `k = 3`, place mailboxes at `2`, `9`, and
`20`, serving groups `[1,4]`, `[8,10]`, and `[20]`. Their total distance is
`(|1-2|+|4-2|) + (|8-9|+|10-9|) + 0 = 3 + 2 + 0 = 5`.

## 1. Understand

- **Unknown:** The minimum total distance.
- **Given / data:** House positions on a number line and the number of mailboxes.
- **Condition / constraints:** A mailbox serves houses along the 1D line; distances are absolute differences.
- **In my own words:** Partition the ordered houses into groups and place one mailbox for each group.
- **Edge cases:** One mailbox, one mailbox per house, unevenly spaced positions.

## 2. Plan

- **Brute force:** Enumerate ways to split the sorted houses into `k` groups.
- **Key insight:** For any fixed contiguous group, its median minimizes the sum of distances; dynamic programming chooses the groups.

## 3. Carry Out

- Sort the houses.
- Precompute the cost of serving each interval from one mailbox, placed at that interval's median.
- Use dynamic programming over the number of houses served and mailboxes placed.

## Related Problems

- [LeetCode 462: Minimum Moves to Equal Array Elements II](../0462-minimum-moves-to-equal-array-elements-ii/notes.md) — the one-group, one-mailbox median fact.
- [LeetCode 1769: Minimum Number of Operations to Move All Balls to Each Box](../1769-minimum-number-of-operations-to-move-all-balls-to-each-box/notes.md) — computes the travel cost to every possible 1D destination.
- [LeetCode 2463: Minimum Total Distance Traveled](../2463-minimum-total-distance-traveled/notes.md) — adds factory capacities and an assignment constraint.
- [LeetCode 2448: Minimum Cost to Make Array Equal](../2448-minimum-cost-to-make-array-equal/notes.md) — weighted absolute-distance costs and weighted medians.
- [LeetCode 296: Best Meeting Point](../0296-best-meeting-point/notes.md) — one centre in 2D under Manhattan distance.
- [LeetCode 1515: Best Position for a Service Centre](../1515-best-position-for-a-service-centre/notes.md) — one centre in 2D under Euclidean distance.
