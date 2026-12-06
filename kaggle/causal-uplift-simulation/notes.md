# Causal Uplift Simulation

- Platform / link: Own out-of-box ML experiment
- Difficulty: Advanced causal machine learning

## Understand

- Target: Predict individual treatment effect, not raw outcome.
- Data: Covariates, randomized treatment, observed outcome.
- Leakage: Never expose treatment assignment or post-treatment variables to a naively trained outcome model.
- Edge cases: Selection bias, class imbalance, heterogeneity, unobserved confounding.

## Plan

- Baseline: T-learners and S-learners.
- Validation: randomized held-out folds, uplift curve, Qini coefficient.
- Key insight: Separate counterfactual branches and estimate the difference on out-of-fold predictions.
