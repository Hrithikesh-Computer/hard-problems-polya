# Model Calibration and Fairness

- Platform / link: Own responsible-AI project
- Difficulty: Advanced ML reliability

## Understand

- Unknown: Detect miscalibration and disparate error across groups.
- Given: predicted probabilities, labels, and protected/group identifiers.
- Conditions: Report calibration, equalized opportunity, demographic parity, and uncertainty; avoid claiming fairness from one metric alone.
- Edge cases: small groups, overlapping groups, high-precision probabilities, selection bias.

## Plan

- Simplest case: binary classifier with five probability bins.
- Brute force: recompute every subgroup metric directly.
- Key insight: calibration and fairness constraints measure different properties and can conflict; state the intended use and metric tradeoffs.
