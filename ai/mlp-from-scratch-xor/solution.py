import math
import random


def tanh(value: float) -> float:
    return math.tanh(value)


def forward(xs: list[float], weights1: list[list[float]], bias1: list[float], weights2: list[float], bias2: float) -> tuple[float, list[float]]:
    hidden = [tanh(sum(xs[i]*weights1[i][j] for i in range(len(xs)))+bias1[j]) for j in range(len(weights1[0]))]
    output = tanh(sum(hidden[j]*weights2[j] for j in range(len(hidden)))+bias2)
    return output, hidden


def predict(x: list[float], weights1: list[list[float]], bias1: list[float], weights2: list[float], bias2: float) -> int:
    output, _ = forward(x, weights1, bias1, weights2, bias2)
    return int(output >= 0)
