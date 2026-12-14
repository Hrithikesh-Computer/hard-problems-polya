# TrackML Particle Tracking

- Platform / link: Kaggle TrackML / https://www.kaggle.com/c/trackml-particle-identification
- Difficulty (site rating): Research-scale featured competition
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Recover curved trajectories from sparse detector hits.

## Use-Case Story

A particle detector records many sensor hits after a collision. Physicists need to group compatible hits into trajectories so they can infer which path each charged particle followed through the detector.

## Problem Statement

- **Inputs / data:** Detector geometry, per-hit coordinates, truth labels in training events.
- **Required result / objective:** Assign detector hits to charged-particle tracks.
- **Constraints / evaluation criteria:** Reproduce the competition metric and event-level submission format.

## Visualized

For three toy detector hits with coordinates `[[1, 0, 0], [2, 0, 0],
[3, 0, 0]]`, a geometric candidate-edge rule may connect adjacent hits if
their separation is below its chosen threshold. Those edges form a candidate
path, not an assigned particle track: event context, detector geometry, and
the competition scoring rule are still needed to resolve tracks.

## 1. Understand

- Unknown: Assign detector hits to charged-particle tracks.
- Given / data: Detector geometry, per-hit coordinates, truth labels in training events.
- Condition / constraints: Reproduce the competition metric and event-level submission format.
- In my own words: Recover curved trajectories from sparse detector hits.
- Small example worked by hand:
- Edge cases: Noise hits, high pileup, shared hits, missing detector layers.

## 2. Plan

- Simplest special case: RANSAC-style lines on a two-layer event subset.
- Brute force: Exhaustive pairwise hit connections for tiny events.
- Key insight:

## 3. Carry Out

- Algorithm steps:
- Why it is correct:
- Code: `baseline.py`

## 4. Look Back

- Stress test passed?
- Time / space complexity:
- Alternative solutions:
- Re-solve dates: +1 week / +1 month / +3 months

## Runnable preprocessing baseline and data limits

`baseline.py` provides cylindrical-coordinate preprocessing and `candidate_edges(hits, ...)`, which builds a thresholded geometric graph for small arrays of `[x, y, z]` hits. Its pairwise search is quadratic and is an educational candidate-generation example, not a TrackML track assignment or valid competition submission. TrackML event files, detector geometry, truth labels, and official event scoring are not included; performance and competition-format output cannot be established here. No leaderboard score is claimed.

Run the synthetic tests from the repository root with `pytest kaggle/trackml-particle-tracking/test_baseline.py`.
