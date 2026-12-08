# Diophantine Equation

- Platform / link: Project Euler / https://projecteuler.net/problem=66
- Difficulty (site rating): 40%+ (verify current rating)
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Search Pell-equation solutions efficiently and compare their minimal x values.

## Use-Case Story

A number theorist compares Pell equations for nonsquare values of $D$ up to 1000. For each one they find the smallest positive solution, then identify which equation requires the largest minimal $x$.

## Problem Statement

- **Inputs / data:** D is a positive integer <= 1000 and is not a perfect square.
- **Required result / objective:** D <= 1000 for which x^2 - D y^2 = 1 has the largest minimal x.
- **Constraints / evaluation criteria:** Find minimal positive solution in x for each D, then maximize x.

## 1. Understand

- **Unknown:** D <= 1000 for which x^2 - D y^2 = 1 has the largest minimal x.
- **Given / data:** D is a positive integer <= 1000 and is not a perfect square.
- **Condition / constraints:** Find minimal positive solution in x for each D, then maximize x.
- **In my own words:** Search Pell-equation solutions efficiently and compare their minimal x values.
- **Small example worked by hand:** D = 2 gives x = 3, y = 2.
- **Edge cases:** Perfect square D has no positive Pell solution; y = 0 excluded.

## 2. Plan

- **Seen this or part of it before?**
- **Related problem I already solved:**
- **Simpler version I can solve first:** Compute continued-fraction convergents for D = 2, 3, 5.
- **Brute force + complexity:** Iterate y and test whether 1 + D*y*y is a square; not viable at D = 1000.
- **Ideas tried that FAILED (and why):**
- **Key insight:**

## 2b. Geometry / Physics Setup

Not applicable.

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
- **Where else can this idea be used?** (link `patterns/number-theory.md`)
- **Re-solve dates:** +1 week / +1 month / +3 months
