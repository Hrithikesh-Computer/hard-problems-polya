import numpy as np
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold


def train_test_auc(features_train, features_test, classifier) -> float:
    features_train = np.asarray(features_train)
    features_test = np.asarray(features_test)
    if features_train.ndim != 2 or features_test.ndim != 2:
        raise ValueError("train and test features must be two-dimensional")
    if features_train.shape[1] != features_test.shape[1]:
        raise ValueError("train and test must have the same feature columns")
    if len(features_train) < 2 or len(features_test) < 2:
        raise ValueError("train and test must each contain at least two rows")
    if not np.isfinite(features_train).all() or not np.isfinite(features_test).all():
        raise ValueError("features must contain only finite values")
    features = np.vstack((features_train, features_test))
    labels = np.concatenate((np.zeros(len(features_train)), np.ones(len(features_test))))

    probabilities = np.zeros(len(features))
    folds = min(5, len(features_train), len(features_test))
    for train_indices, test_indices in StratifiedKFold(n_splits=folds, shuffle=True, random_state=0).split(
        features, labels
    ):
        model = classifier()
        model.fit(features[train_indices], labels[train_indices])
        probabilities[test_indices] = model.predict_proba(features[test_indices])[:, 1]
    return float(roc_auc_score(labels, probabilities))


def feature_shift_report(train, test) -> dict[str, float]:
    """Return simple standardized mean differences by numeric feature."""
    report: dict[str, float] = {}
    for name in getattr(train, "columns", []):
        if name not in getattr(test, "columns", []):
            continue
        train_values = np.asarray(train[name], dtype=float)
        test_values = np.asarray(test[name], dtype=float)
        train_values = train_values[np.isfinite(train_values)]
        test_values = test_values[np.isfinite(test_values)]
        if len(train_values) == 0 or len(test_values) == 0:
            continue
        pooled = np.concatenate((train_values, test_values))
        scale = float(pooled.std())
        report[name] = 0.0 if scale == 0 else float((test_values.mean() - train_values.mean()) / scale)
    return report
