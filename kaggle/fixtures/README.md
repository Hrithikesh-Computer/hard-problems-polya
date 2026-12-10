# Kaggle Synthetic Fixtures

These CSV fixtures are deterministic, dependency-free smoke-test data. They are
not downloaded competition data and must not be used to imply Kaggle
leaderboard readiness.

- `classification.csv`: 40 text/label/group rows for split and multilabel-style
  helper tests.
- `forecasting.csv`: 90 item/time/target rows for rolling and horizon helpers.
- `adversarial_validation.csv`: 60 train/test rows for distribution-shift
  helper tests.
