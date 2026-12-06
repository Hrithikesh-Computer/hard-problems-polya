# Adversarial Validation

- Platform / link: Own out-of-box ML diagnostic
- Difficulty: Intermediate-to-advanced validation

## Understand

- Unknown: Which distribution shift features separate train from test.
- Given: Train and test covariates.
- Goal: Identify leakage-like shift and construct a more realistic validation split.
- Edge checks: categorical columns, missing values, duplicate IDs, target leakage.

## Plan

- Simpler case: One numeric feature shifted by a constant.
- Baseline: Logistic classifier using train/test labels.
- Key insight: High cross-validation AUC for train-versus-test indicates exploitable distribution shift.
