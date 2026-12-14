# Dynamic Connectivity

- Platform / link: CSES / https://cses.fi/problemset/task/2133
- Difficulty (site rating): Advanced Techniques / high
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Maintain components despite offline edge toggles.

## Use-Case Story

A communications network gains and loses links over time, and an operator asks whether two sites can still reach one another after each change. Because all updates and queries are known in advance, the timeline can be processed offline.

## Problem Statement

- **Inputs / data:** A graph, edge insertions/deletions, and connectivity queries.
- **Required result / objective:** Answer whether two vertices are connected after every edge update.
- **Constraints / evaluation criteria:** Process updates and queries in one timeline.

## Visualized

Start with vertices `{1,2,3}` and edge `{1,2}`. A query asking whether `1`
and `2` are connected returns yes. After deleting `{1,2}`, the same query
returns no; vertex `3` remains isolated throughout. The answer depends on the
graph state at each point in the update timeline.

## 1. Understand

- Unknown: Answer whether two vertices are connected after every edge update.
- Given / data: A graph, edge insertions/deletions, and connectivity queries.
- Condition / constraints: Process updates and queries in one timeline.
- In my own words: Maintain components despite offline edge toggles.
- Small example worked by hand:
- Edge cases: Parallel? Bridges? Self-loops? Repeated updates of same edge.

## 2. Plan

- Simplest special case: Static graph plus DFS per query.
- Brute force: Rebuild/re-run DSU after every update.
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
