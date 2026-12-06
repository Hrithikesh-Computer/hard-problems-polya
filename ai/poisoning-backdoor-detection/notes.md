# Data Poisoning and Backdoor Detection

- Platform / link: Own AI security project
- Difficulty: Advanced ML security

## Understand

- Unknown: Detect anomalous training examples or triggers that may poison a model.
- Given: Training features/labels or activation clusters.
- Conditions: Compare clean vs poisoned validation behavior and detect trigger-like associations.
- Edge cases: rare legitimate classes, duplicate inputs, label noise, adaptive attacker.

## Plan

- Simplest case: flip-label subset in otherwise separable data.
- Brute force: retrain after removing each candidate cluster.
- Key insight: poisoning may show as an isolated activation cluster or unusually strong label association; verify out-of-distribution behavior before concluding.
