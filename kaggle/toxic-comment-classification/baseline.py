def average_column_auc(scores: list[list[float]], labels: list[list[int]]) -> float:
    if not labels:
        return 0.0
    if len(scores) != len(labels):
        raise ValueError("scores and labels must have equal length")
    columns = len(labels[0])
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
