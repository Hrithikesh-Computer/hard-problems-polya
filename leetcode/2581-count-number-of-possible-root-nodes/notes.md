# Count Number of Possible Root Nodes

- Platform / link: LeetCode 2581 / https://leetcode.com/problems/count-number-of-possible-root-nodes/
- Difficulty (site rating): Hard (verify)
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Test many possible roots using a rerooting invariant.

## Use-Case Story

An investigator has a set of guesses about which way each tree edge points from a chosen root. They want to count the possible roots for which at least the required number of guesses are correct.

## Problem Statement

- **Inputs / data:** Undirected tree edges and a set of correct directed guesses.
- **Required result / objective:** Number of nodes that can be the root while satisfying at least k guessed directed edges.
- **Constraints / evaluation criteria:** Re-root the tree and update the guessed-edge count efficiently.

## 1. Understand

- Unknown: Number of nodes that can be the root while satisfying at least k guessed directed edges.
- Given / data: Undirected tree edges and a set of correct directed guesses.
- Condition / constraints: Re-root the tree and update the guessed-edge count efficiently.
- In my own words: Test many possible roots using a rerooting invariant.
- Small example worked by hand:
- Edge cases: Empty guess set, all guesses valid, star and chain trees.

## 2. Plan

- Seen this or part of it before?
- Related problem I already solved:
- Simplest special case: Root 0 and calculate by DFS.
- Brute force: Rebuild and count every root independently.
- Key insight:

## 3. Carry Out

- Algorithm steps:
- Why it is correct:
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress test passed?
- Time / space complexity:
- Alternative solutions:
- Re-solve dates: +1 week / +1 month / +3 months
