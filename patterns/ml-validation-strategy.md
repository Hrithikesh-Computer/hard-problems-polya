# Machine Learning Validation Strategy

- **Recognise it when:** competition scoring depends on unseen data, especially with time, groups, users, locations, or near-duplicate samples.
- **Core idea:** reproduce the test-generating process in validation. Build a simple baseline, split before feature engineering where leakage is possible, and use error analysis to guide changes.
- **Template code:** document split logic, metric, random seed, and fold-level scores before model iteration.
- **Problems that used it:**
- **Common pitfalls:** random split for temporal/grouped data; target leakage; tuning on the public leaderboard; preprocessing fit on validation/test data; optimizing a proxy metric that differs from scoring.
