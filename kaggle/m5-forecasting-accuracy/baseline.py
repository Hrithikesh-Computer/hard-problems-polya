def seasonal_naive(train, horizon: int = 28, season_length: int = 7):
    """Generate a weekly repeating last-season forecast for each series."""
    if horizon < 1:
        raise ValueError("horizon must be positive")
    if season_length < 1:
        raise ValueError("season_length must be positive")
    if hasattr(train, "iloc"):
        rows = train.iloc[:, -season_length:].to_numpy()
    else:
        rows = train

    if getattr(rows, "ndim", 2) != 2:
        raise ValueError("train must be a two-dimensional series-by-time matrix")

    predictions = []
    for row in rows:
        tail = list(row[-season_length:]) if len(row) >= season_length else list(row)
        if not tail:
            predictions.append([0.0] * horizon)
        else:
            predictions.append([float(tail[index % len(tail)]) for index in range(horizon)])
    return predictions
