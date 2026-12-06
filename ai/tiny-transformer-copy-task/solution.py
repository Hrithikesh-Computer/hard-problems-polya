import math


def softmax(values: list[float]) -> list[float]:
    maximum = max(values)
    exponentials = [math.exp(value-maximum) for value in values]
    total = sum(exponentials)
    return [value/total for value in exponentials]


def scaled_dot_product_attention(query: list[float], keys: list[list[float]], values: list[list[float]]) -> list[float]:
    dimension = len(query)
    scores = [sum(query[i]*key[i] for i in range(dimension))/math.sqrt(dimension) for key in keys]
    weights = softmax(scores)
    return [sum(weights[j]*values[j][i] for j in range(len(values))) for i in range(len(values[0]))]


def attention_mask(length: int) -> list[list[float]]:
    """Return causal mask with 0.0 for visible positions and -inf for future positions."""
    return [[0.0 if j <= i else float('-inf') for j in range(length)] for i in range(length)]
