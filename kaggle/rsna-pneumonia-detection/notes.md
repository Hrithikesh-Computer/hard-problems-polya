# RSNA Pneumonia Detection

- Platform / link: Kaggle RSNA Pneumonia Detection Challenge
- Difficulty: Research/AI competition

## Introduction

The task is: Detect lung-opacities and output localization boxes in chest radiographs.

## Use-Case Story

A radiology team wants to prioritize chest images that may contain lung opacities. A model predicts both whether a finding is present and where it appears so a clinician can review the image efficiently.

## Problem Statement

- **Inputs / data:** DICOM images and annotations.
- **Required result / objective:** Detect lung-opacities and output localization boxes in chest radiographs.
- **Constraints / evaluation criteria:** Relevant model or validation rule: patient-level/subject-level splits. Confirm exact source limits and evaluation criteria before implementation.

## Understand

- Unknown: Detect lung-opacities and output localization boxes in chest radiographs.
- Given: DICOM images and annotations.
- Metric: mean average precision over acceptable localization/overlap.
- Edge cases: missing laterality, duplicate studies, low-quality scans, class imbalance.

## Plan

- Baseline: binary classification by subject before boxes.
- Validation: patient-level/subject-level splits.
- Key insight: leakage-free subject separation and class imbalance are more important initially than exotic architectures.
