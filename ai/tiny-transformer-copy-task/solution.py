import math


def softmax(values: list[float]) -> list[float]:
    if not values:
        raise ValueError("softmax requires at least one value")
    if not all(math.isfinite(value) for value in values):
        raise ValueError("softmax inputs must be finite")
    maximum = max(values)
    exponentials = [math.exp(value - maximum) for value in values]
    total = sum(exponentials)
    return [value / total for value in exponentials]


def scaled_dot_product_attention(query: list[float], keys: list[list[float]], values: list[list[float]]) -> list[float]:
    if not query:
        raise ValueError("query must not be empty")
    if not keys or not values:
        raise ValueError("keys and values must not be empty")
    dimension = len(query)
    if any(len(key) != dimension for key in keys):
        raise ValueError("query and key dimensions must match")
    if len(keys) != len(values):
        raise ValueError("keys and values must have equal length")
    if any(len(value) != len(values[0]) for value in values):
        raise ValueError("all value vectors must have the same dimension")
    attention_values = query + [value for key in keys for value in key] + [value for row in values for value in row]
    if not all(math.isfinite(item) for item in attention_values):
        raise ValueError("attention inputs must contain only finite values")
    scores = [sum(query[i] * key[i] for i in range(dimension)) / math.sqrt(dimension) for key in keys]
    if not all(math.isfinite(score) for score in scores):
        raise ValueError("attention scores must be finite")
    weights = softmax(scores)
    return [sum(weights[j] * values[j][i] for j in range(len(values))) for i in range(len(values[0]))]


def generate_copy_batch(
    batch_size: int, minimum_length: int, maximum_length: int, vocabulary_size: int, seed: int = 0
) -> list[tuple[list[int], list[int]]]:
    import random

    if batch_size < 0:
        raise ValueError("batch_size must be non-negative")
    if vocabulary_size < 1:
        raise ValueError("vocabulary_size must be positive")
    if minimum_length < 1 or maximum_length < minimum_length:
        raise ValueError("invalid copy lengths")
    randomizer = random.Random(seed)
    batch = []
    for _ in range(batch_size):
        length = randomizer.randint(minimum_length, maximum_length)
        sequence = [randomizer.randrange(vocabulary_size) for _ in range(length)]
        batch.append((sequence, sequence[:]))
    return batch


def attention_mask(length: int) -> list[list[float]]:
    if length < 0:
        raise ValueError("length must be non-negative")
    return [[0.0 if j <= i else float("-inf") for j in range(length)] for i in range(length)]
