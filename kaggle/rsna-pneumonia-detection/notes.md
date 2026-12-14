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

## Visualized

Imagine two radiograph studies from patient `P1` and one from patient `P2`.
Assigning `P1`'s studies to the training fold means neither should appear in
validation; otherwise the model could benefit from patient-specific similarity.
For a hypothetical predicted box, localization is a separate check from the
patient-level split. This illustrates validation grouping, not a medical
finding or model result.

## Understand

- Unknown: Detect lung-opacities and output localization boxes in chest radiographs.
- Given: DICOM images and annotations.
- Metric: mean average precision over acceptable localization/overlap.
- Edge cases: missing laterality, duplicate studies, low-quality scans, class imbalance.

## Plan

- Baseline: binary classification by subject before boxes.
- Validation: patient-level/subject-level splits.
- Key insight: leakage-free subject separation and class imbalance are more important initially than exotic architectures.

## Runnable validation helper and data limits

`baseline.py` includes `patient_group_splits(patient_ids, labels, folds=5)` to keep a patient's studies together and a small set-based `mean_dice` helper for mask overlap. Dice is not the challenge's localization mean-average-precision metric; these helpers do not train a detector or produce official bounding-box submissions. DICOM images, annotations, patient metadata, and the competition scoring code are absent, and no DICOM/image dependencies or model access are assumed. No detection performance or leaderboard score is claimed.

Run the synthetic tests from the repository root with `pytest kaggle/rsna-pneumonia-detection/test_baseline.py`.
