def seasonal_naive(train, horizon: int = 28, season_length: int = 7):
    """Generate a weekly repeating last-season forecast for each series."""
    if hasattr(train, "iloc"):
        rows = train.iloc[:, -season_length:].to_numpy()
    else:
        rows = train

    predictions = []
    for row in rows:
        tail = list(row[-season_length:]) if len(row) >= season_length else list(row)
        if not tail:
            predictions.append([0.0] * horizon)
        else:
            predictions.append([float(tail[index % len(tail)]) for index in range(horizon)])
    return predictions
