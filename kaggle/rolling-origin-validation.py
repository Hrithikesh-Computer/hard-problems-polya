def rolling_origin_splits(length: int, initial_size: int, horizon: int) -> list[tuple[list[int], list[int]]]:
    if length <= 0 or initial_size < 1 or horizon < 1:
        raise ValueError("length, initial_size, and horizon must be positive")
    if initial_size >= length:
        raise ValueError("initial_size must be smaller than length")
    splits = []
    train_end = initial_size
    while train_end < length:
        test_end = min(train_end + horizon, length)
        splits.append((list(range(train_end)), list(range(train_end, test_end))))
        train_end = test_end
    return splits
