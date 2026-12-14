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

## Visualized

For directed edges `1 → 2` and `2 → 3`, query `(1,3)` returns yes because the
path `1 → 2 → 3` exists. Query `(3,1)` returns no because the edges are
directed, and query `(2,2)` is reachable by a zero-edge path. These are
reachability checks, not shortest-path queries.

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

- **Algorithm steps:** Use iterative Kosaraju to find strongly connected components, condense them into a DAG, then process reverse topological order to store each component's reachable components as an integer bitset.
- **Why it is correct (invariant / proof sketch):** Vertices in one SCC reach each other. In the condensation DAG, a component reaches itself and every component reachable from an outgoing neighbor. Reverse topological processing therefore computes the exact transitive closure; a query becomes a bit lookup.
- **Code:** `solution.py`; brute force: `brute.py`

## 4. Look Back

- **Stress test passed?** Yes: seeded random graphs matched per-query DFS; cyclic, disconnected, self-query, invalid-label, and 2,500-node chain cases pass.
- **Time / space complexity:** SCC construction is `O(n+m)`. DAG bitset propagation uses `O((c+e_c) * c / w)` machine-word work in the dense worst case, with `O(c^2/w + n+m)` storage, where c is the number of SCCs, `e_c` condensation edges, and w the integer bit width. Query answering is O(1) bit lookup after preprocessing.
- **Alternative solutions:**
- **Key insight in ONE sentence:**
- **What blocked me:**
- **Where else can this idea be used?** (link `patterns/union-find.md`)
- **Re-solve dates:** +1 week / +1 month / +3 months
