# Deepfake Detection Challenge

- Platform / link: Kaggle Deepfake Detection Challenge
- Difficulty: Research/AI competition

## Introduction

The task is: Classify whether a video is real or synthetically manipulated.

## Use-Case Story

A media review team receives a video and needs a signal for whether it may have been synthetically manipulated. The model helps prioritize human review; it is not treated as proof by itself.

## Problem Statement

- **Inputs / data:** video frames and labels.
- **Required result / objective:** Classify whether a video is real or synthetically manipulated.
- **Constraints / evaluation criteria:** subject-level/grouped validation, temporal consistency, frame sampling, and compression robustness.

## Understand

- Unknown: Classify whether a video is real or synthetically manipulated.
- Given: video frames and labels.
- Conditions: subject-level/grouped validation, temporal consistency, frame sampling, and compression robustness.
- Edge cases: multiple people, low resolution, frame corruption, known-manipulation leakage.

## Plan

- Baseline: one frame per video + image classifier.
- Stronger: temporal networks and forensic feature heads.
- Key insight: matching actor/subject splits avoids memorizing identities instead of manipulation cues.

## Runnable preprocessing/validation helper and data limits

`baseline.py` supplies seeded frame-index sampling, temporal probability aggregation, and `grouped_video_splits(video_groups, labels, folds=5)` for group-isolated validation. The split helper expects labels at video-row level and group IDs identifying subjects or source videos; the grouping choice must prevent identity leakage in the actual dataset. No video decoder, frame classifier, competition videos/labels, or trained weights are provided, so this is not a video detector or valid submission. No performance or leaderboard score is claimed.

Run the synthetic tests from the repository root with `pytest kaggle/deepfake-detection-challenge/test_baseline.py`.
