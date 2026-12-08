# Adversarial Robustness of a Neural Network

- Platform / link: Own AI security/robustness project
- Difficulty: Advanced ML and AI security

## Introduction

The task is: How to make a small image classifier robust to bounded perturbations.

## Use-Case Story

An engineer is testing an image classifier before using it to inspect products. They want to know whether tiny, visually insignificant pixel changes could make the model mistake a damaged item for an acceptable one.

## Problem Statement

- **Inputs / data:** Clean training/test images and an allowed L-infinity perturbation radius.
- **Required result / objective:** How to make a small image classifier robust to bounded perturbations.
- **Constraints / evaluation criteria:** Compare clean accuracy, adversarial accuracy, confidence calibration, and attack success.

## 1. Understand

- Unknown: How to make a small image classifier robust to bounded perturbations.
- Given: Clean training/test images and an allowed L-infinity perturbation radius.
- Conditions: Compare clean accuracy, adversarial accuracy, confidence calibration, and attack success.
- Edge cases: unseen attack step sizes, constant-pixel images, out-of-distribution inputs.

## 2. Plan

- Simplest special case: Linear classifier on two-dimensional points.
- Brute force: Dense grid search inside the perturbation box for tiny inputs.
- Key insight: Fast Gradient Sign Method approximates the steepest first-order loss direction, and adversarial training repeatedly adds those examples.

## 3. Carry Out

- Implement FGSM, PGD, adversarial training, and certified/empirical robustness checks.
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back
- Compare clean and adversarial accuracy.
- Check whether robustness transfers to a stronger attack.
