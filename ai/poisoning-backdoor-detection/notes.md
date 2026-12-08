# Data Poisoning and Backdoor Detection

- Platform / link: Own AI security project
- Difficulty: Advanced ML security

## Introduction

The task is: Detect anomalous training examples or triggers that may poison a model.

## Use-Case Story

A data curator suspects that a training set contains mislabeled examples or a hidden trigger that changes model behavior. They inspect suspicious patterns before trusting a model trained on that data.

## Problem Statement

- **Inputs / data:** Training features/labels or activation clusters.
- **Required result / objective:** Detect anomalous training examples or triggers that may poison a model.
- **Constraints / evaluation criteria:** Compare clean vs poisoned validation behavior and detect trigger-like associations.

## Understand

- Unknown: Detect anomalous training examples or triggers that may poison a model.
- Given: Training features/labels or activation clusters.
- Conditions: Compare clean vs poisoned validation behavior and detect trigger-like associations.
- Edge cases: rare legitimate classes, duplicate inputs, label noise, adaptive attacker.

## Plan

- Simplest case: flip-label subset in otherwise separable data.
- Brute force: retrain after removing each candidate cluster.
- Key insight: poisoning may show as an isolated activation cluster or unusually strong label association; verify out-of-distribution behavior before concluding.
