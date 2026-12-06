# Deepfake Detection Challenge

- Platform / link: Kaggle Deepfake Detection Challenge
- Difficulty: Research/AI competition

## Understand

- Unknown: Classify whether a video is real or synthetically manipulated.
- Given: video frames and labels.
- Conditions: subject-level/grouped validation, temporal consistency, frame sampling, and compression robustness.
- Edge cases: multiple people, low resolution, frame corruption, known-manipulation leakage.

## Plan

- Baseline: one frame per video + image classifier.
- Stronger: temporal networks and forensic feature heads.
- Key insight: matching actor/subject splits avoids memorizing identities instead of manipulation cues.
