import math


def softmax(values: list[float]) -> list[float]:
    maximum = max(values)
    exponentials = [math.exp(value - maximum) for value in values]
    total = sum(exponentials)
    return [value / total for value in exponentials]


def scaled_dot_product_attention(query: list[float], keys: list[list[float]], values: list[list[float]]) -> list[float]:
    dimension = len(query)
    scores = [sum(query[i] * key[i] for i in range(dimension)) / math.sqrt(dimension) for key in keys]
    weights = softmax(scores)
    return [sum(weights[j] * values[j][i] for j in range(len(values))) for i in range(len(values[0]))]


def generate_copy_batch(
    batch_size: int, minimum_length: int, maximum_length: int, vocabulary_size: int, seed: int = 0
) -> list[tuple[list[int], list[int]]]:
    import random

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
