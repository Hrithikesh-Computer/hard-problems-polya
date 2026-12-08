# Reachability Queries

- Platform / link: CSES / https://cses.fi/problemset/task/2143
- Difficulty (site rating): Advanced Techniques (high difficulty)
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Preprocess a directed graph and answer on/off reachability questions.

## Use-Case Story

A build system stores directed dependencies between tasks. Before scheduling work, it answers many questions of the form “does completing task A eventually make task B reachable?”

## Problem Statement

- **Inputs / data:** A directed graph and q reachability queries.
- **Required result / objective:** Whether node b is reachable from node a for each query.
- **Constraints / evaluation criteria:** Answer all queries efficiently, including repeated reachability checks.

## 1. Understand

- **Unknown:** Whether node b is reachable from node a for each query.
- **Given / data:** A directed graph and q reachability queries.
- **Condition / constraints:** Answer all queries efficiently, including repeated reachability checks.
- **In my own words:** Preprocess a directed graph and answer on/off reachability questions.
- **Small example worked by hand:**
- **Edge cases:** Disconnected nodes, cycles, self loops, duplicate queries.

## 2. Plan

- **Seen this or part of it before?**
- **Related problem I already solved:**
- **Simpler version I can solve first:** DFS/BFS per query for a small graph.
- **Brute force + complexity:** Run DFS for every query; O(q(n+m)).
- **Ideas tried that FAILED (and why):**
- **Key insight:**

## 3. Carry Out

- **Algorithm steps:**
- **Why it is correct (invariant / proof sketch):**
- **Code:** `solution.py`; brute force: `brute.py`

## 4. Look Back

- **Stress test passed?**
- **Time / space complexity:**
- **Alternative solutions:**
- **Key insight in ONE sentence:**
- **What blocked me:**
- **Where else can this idea be used?** (link `patterns/union-find.md`)
- **Re-solve dates:** +1 week / +1 month / +3 months
