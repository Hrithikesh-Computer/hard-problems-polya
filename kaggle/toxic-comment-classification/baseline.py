import numpy as np


def train_tfidf_baseline(texts, labels, max_features: int = 100_000):
    """Fit an offline word n-gram TF-IDF / one-vs-rest logistic baseline."""
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.multiclass import OneVsRestClassifier
    from sklearn.pipeline import make_pipeline

    texts = list(texts)
    labels = np.asarray(labels)
    if len(texts) == 0 or labels.ndim != 2 or len(texts) != len(labels):
        raise ValueError("texts and a non-empty two-dimensional labels matrix are required")
    if max_features < 1:
        raise ValueError("max_features must be positive")
    if not np.isin(labels, [0, 1]).all():
        raise ValueError("labels must be binary")
    return make_pipeline(
        TfidfVectorizer(ngram_range=(1, 2), max_features=max_features, sublinear_tf=True),
        OneVsRestClassifier(LogisticRegression(max_iter=1000)),
    ).fit(texts, labels)


def average_column_auc(scores: list[list[float]], labels: list[list[int]]) -> float:
    if not labels:
        return 0.0
    if len(scores) != len(labels):
        raise ValueError("scores and labels must have equal length")
    columns = len(labels[0])
    if any(len(row) != columns for row in scores) or any(len(row) != columns for row in labels):
        raise ValueError("scores and labels must be rectangular with matching columns")
    column_scores = []
    for column in range(columns):
        positive = [scores[row][column] for row in range(len(labels)) if labels[row][column] == 1]
        negative = [scores[row][column] for row in range(len(labels)) if labels[row][column] == 0]
        if not positive or not negative:
            continue
        wins = sum(p > n for p in positive for n in negative)
        ties = sum(p == n for p in positive for n in negative)
        column_scores.append((wins + 0.5 * ties) / (len(positive) * len(negative)))
    return sum(column_scores) / len(column_scores) if column_scores else 0.0


def rank_scores(scores: list[float]) -> list[float]:
    return [sum(score < other for other in scores) / (len(scores) - 1) if len(scores) > 1 else 0.5 for score in scores]
