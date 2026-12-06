# M5 Forecasting Accuracy

- Platform / link: Kaggle / https://www.kaggle.com/c/m5-forecasting-accuracy
- Difficulty (site rating): Featured forecasting competition
- Date started: | Date solved: | Total time:
- Hint ladder level reached (0–4):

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
