# Adversarial Validation

- Platform / link: Own out-of-box ML diagnostic
- Difficulty: Intermediate-to-advanced validation

## Introduction

The task is: Which distribution shift features separate train from test.

## Use-Case Story

Before trusting cross-validation, a competition participant trains a classifier to distinguish training rows from test rows. Strong separation warns that the two sets may come from different distributions and that validation needs extra care.

## Problem Statement

- **Inputs / data:** Train and test covariates.
- **Required result / objective:** Which distribution shift features separate train from test.
- **Constraints / evaluation criteria:** Exact limits, assumptions, and evaluation criteria are not recorded in this note; verify them against the linked source before implementation.

## Understand

- Unknown: Which distribution shift features separate train from test.
- Given: Train and test covariates.
- Goal: Identify leakage-like shift and construct a more realistic validation split.
- Edge checks: categorical columns, missing values, duplicate IDs, target leakage.

## Plan

- Simpler case: One numeric feature shifted by a constant.
- Baseline: Logistic classifier using train/test labels.
- Key insight: High cross-validation AUC for train-versus-test indicates exploitable distribution shift.
