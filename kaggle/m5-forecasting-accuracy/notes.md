# M5 Forecasting Accuracy

- Platform / link: Kaggle / https://www.kaggle.com/c/m5-forecasting-accuracy
- Difficulty (site rating): Featured forecasting competition
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

## Introduction

Build a model that forecasts many series while respecting hierarchy and seasonality.

## Use-Case Story

A retailer must plan inventory for thousands of products across stores before the next sales horizon. Calendar events, prices, seasonality, and the hierarchy of product and store totals all affect useful forecasts.

## Problem Statement

- **Inputs / data:** Calendar, sales, and prices data; train/test calendar split.
- **Required result / objective:** Hierarchical retail sales forecasts for the required horizon.
- **Constraints / evaluation criteria:** Metric, public/private split, submission format, and leakage rules must match the competition.

## Visualized

For one hypothetical daily series with recent sales `[4, 7, 5, 6, 8, 3, 9]`,
a weekly seasonal-naive forecast repeats that last seven-day pattern for the
next week: `[4, 7, 5, 6, 8, 3, 9]`. This supplies a simple baseline for one
series; a full competition solution must also handle all required series,
hierarchy, calendar split, metric, and submission format.

## 1. Understand

- **Unknown:** Hierarchical retail sales forecasts for the required horizon.
- **Given / data:** Calendar, sales, and prices data; train/test calendar split.
- **Condition / constraints:** Metric, public/private split, submission format, and leakage rules must match the competition.
- **In my own words:** Build a model that forecasts many series while respecting hierarchy and seasonality.
- **Small example worked by hand:**
- **Edge cases:** Zero-demand series, discontinuous histories, outliers, missing calendar events.

## 2. Plan

- **Seen this or part of it before?**
- **Related problem I already solved:**
- **Simpler version I can solve first:** Naive and seasonal-naive baselines for a few series.
- **Brute force + complexity:** Independent direct forecasts can be expensive for all hierarchies.
- **Ideas tried that FAILED (and why):**
- **Key insight:**

## 3. Carry Out

- **Algorithm steps:**
- **Why it is correct (invariant / proof sketch):**
- **Code:** `baseline.py`

## 4. Look Back

- **Stress test passed?**
- **Time / space complexity:**
- **Alternative solutions:**
- **Key insight in ONE sentence:**
- **What blocked me:**
- **Where else can this idea be used?**
- **Re-solve dates:** +1 week / +1 month / +3 months

## Runnable baseline and data limits

`baseline.py` exposes `seasonal_naive(train, horizon=28, season_length=7)`. Pass a two-dimensional series-by-time matrix (or a pandas DataFrame) to repeat each series' last weekly pattern; short and empty histories are handled explicitly. This is a deliberately simple forecast helper, not a complete M5 submission pipeline. No competition CSVs are included, so hierarchy reconciliation, calendar/price features, exact validation, and official submission formatting remain data-dependent. No leaderboard score is claimed.

Run its synthetic tests from the repository root with `pytest kaggle/m5-forecasting-accuracy/test_baseline.py`.
