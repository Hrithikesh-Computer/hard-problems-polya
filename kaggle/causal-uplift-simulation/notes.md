# Causal Uplift Simulation

- Platform / link: Own out-of-box ML experiment
- Difficulty: Advanced causal machine learning

## Introduction

The task is: Predict individual treatment effect, not raw outcome.

## Use-Case Story

A campaign team can offer a discount to only some customers. They want to target people whose behavior changes because of the offer, rather than people who would purchase anyway, while avoiding leakage from post-treatment information.

## Problem Statement

- **Inputs / data:** Covariates, randomized treatment, observed outcome.
- **Required result / objective:** Predict individual treatment effect, not raw outcome.
- **Constraints / evaluation criteria:** Relevant model or validation rule: Never expose treatment assignment or post-treatment variables to a naively trained outcome model. Confirm exact source limits and evaluation criteria before implementation.

## Visualized

In a randomized toy sample, suppose the treated group's mean outcome is `0.6`
and the control group's is `0.4`. The difference in these group averages is
`0.2`, an estimate of the average treatment effect under the design; it does
not reveal any one person's counterfactual effect. A targeting model must use
pre-treatment covariates and be evaluated on held-out randomized data.

## Understand

- Target: Predict individual treatment effect, not raw outcome.
- Data: Covariates, randomized treatment, observed outcome.
- Leakage: Never expose treatment assignment or post-treatment variables to a naively trained outcome model.
- Edge cases: Selection bias, class imbalance, heterogeneity, unobserved confounding.

## Plan

- Baseline: T-learners and S-learners.
- Validation: randomized held-out folds, uplift curve, Qini coefficient.
- Key insight: Separate counterfactual branches and estimate the difference on out-of-fold predictions.

## Runnable baseline and data limits

`uplift.py` contains a T-learner helper that fits separate treatment/control estimators using a caller-supplied learner factory, plus a cumulative uplift curve for held-out predictions. Supply pre-treatment covariates, binary randomized treatment, and observed outcomes; do not include treatment assignment or post-treatment variables among the covariates. This is a reusable educational baseline, not a causal guarantee: identification depends on the study design and assumptions, and the curve is not an official competition metric. There is no competition data or fitted model in this repository; no causal performance or leaderboard score is claimed.

Run the synthetic tests from the repository root with `pytest kaggle/causal-uplift-simulation/test_uplift.py`.
