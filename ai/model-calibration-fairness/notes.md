# Model Calibration and Fairness

- Platform / link: Own responsible-AI project
- Difficulty: Advanced ML reliability

## Introduction

The task is: Detect miscalibration and disparate error across groups.

## Use-Case Story

A team uses risk scores to decide which cases deserve human review. They need a score of 0.8 to mean roughly the same observed success rate across groups, and they compare group error rates to spot uneven treatment.

## Problem Statement

- **Inputs / data:** predicted probabilities, labels, and protected/group identifiers.
- **Required result / objective:** Detect miscalibration and disparate error across groups.
- **Constraints / evaluation criteria:** Report calibration, equalized opportunity, demographic parity, and uncertainty; avoid claiming fairness from one metric alone.

## Visualized

Suppose four people each receive score `0.8`, and three have label `1`. For this
small score group, the observed positive fraction is `3/4 = 0.75`, close to
but not exactly the predicted probability. If group A has 2 true positives
among 4 actual positives, its true-positive rate is `0.5`; group B's rate must
be calculated from its own positive-label denominator. Calibration and these
group error rates answer different questions, and this tiny sample is too small
to support a fairness conclusion.

## Understand

- Unknown: Detect miscalibration and disparate error across groups.
- Given: predicted probabilities, labels, and protected/group identifiers.
- Conditions: Report calibration, equalized opportunity, demographic parity, and uncertainty; avoid claiming fairness from one metric alone.
- Edge cases: small groups, overlapping groups, high-precision probabilities, selection bias.

## Plan

- Simplest case: binary classifier with five probability bins.
- Brute force: recompute every subgroup metric directly.
- Key insight: calibration and fairness constraints measure different properties and can conflict; state the intended use and metric tradeoffs.
