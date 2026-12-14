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
- **Constraints / evaluation criteria:** This is a synthetic distribution-shift exercise. It has no official metric or competition dataset until a concrete source is supplied.

## Visualized

Suppose a single covariate is `0` for every train row and `1` for every test
row. A train-vs-test classifier using this covariate can separate the two sets
perfectly, signaling a strong shift in this toy example. If both sets instead
contain a similar mix of `0` and `1`, this feature alone may not separate them;
neither result establishes whether a real validation split is representative.

## Understand

- Unknown: Which distribution shift features separate train from test.
- Given: Train and test covariates.
- Goal: Identify leakage-like shift and construct a more realistic validation split.
- Edge checks: categorical columns, missing values, duplicate IDs, target leakage.

## Plan

- Simpler case: One numeric feature shifted by a constant.
- Baseline: Logistic classifier using train/test labels.
- Key insight: High cross-validation AUC for train-versus-test indicates exploitable distribution shift.

## Runnable diagnostic and data limits

`adversarial.py` offers `train_test_auc(train, test, classifier_factory)` for a cross-validated train-vs-test AUC and `feature_shift_report(train, test)` for numeric standardized mean differences. Pass consistently encoded feature matrices to the classifier helper; AUC near 0.5 only says the selected classifier/features did not separate the samples, not that train/test distributions are identical. These diagnostics do not select a valid competition split by themselves. Actual train/test matrices are not present, so no measured shift or competition score is reported.

Run the synthetic tests from the repository root with `pytest kaggle/adversarial-validation/test_adversarial.py`.
