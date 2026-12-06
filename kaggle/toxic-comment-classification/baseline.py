def average_column_auc(scores: list[list[float]], labels: list[list[int]]) -> float:
    if not labels:
        return 0.0
    columns = len(labels[0])
    column_scores = []
    for column in range(columns):
        positive = [scores[row][column] for row in range(len(labels)) if labels[row][column] == 1]
        negative = [scores[row][column] for row in range(len(labels)) if labels[row][column] == 0]
        if not positive or not negative:
            continue
        wins = sum(p > n for p in positive for n in negative)
        ties = sum(p == n for p in positive for n in negative)
        column_scores.append((wins+0.5*ties)/(len(positive)*len(negative)))
    return sum(column_scores)/len(column_scores)
