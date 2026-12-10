import math

import numpy as np


def tanh(value: float) -> float:
    return math.tanh(value)


def forward(
    xs: list[float], weights1: list[list[float]], bias1: list[float], weights2: list[float], bias2: float
) -> tuple[float, list[float]]:
    hidden = [tanh(sum(xs[i] * weights1[i][j] for i in range(len(xs))) + bias1[j]) for j in range(len(weights1[0]))]
    output = tanh(sum(hidden[j] * weights2[j] for j in range(len(hidden))) + bias2)
    return output, hidden


def predict(
    x: list[float], weights1: list[list[float]], bias1: list[float], weights2: list[float], bias2: float
) -> int:
    output, _ = forward(x, weights1, bias1, weights2, bias2)
    return int(output >= 0)


def train_xor(hidden_size: int = 8, epochs: int = 5000, learning_rate: float = 0.05, seed: int = 0) -> dict:
    if hidden_size <= 0:
        raise ValueError("hidden_size must be positive")
    if epochs <= 0:
        raise ValueError("epochs must be positive")
    if learning_rate <= 0:
        raise ValueError("learning_rate must be positive")
    rng = np.random.default_rng(seed)
    x = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
    y = np.array([[0.0], [1.0], [1.0], [0.0]])

    w1 = rng.normal(0.0, 0.5, (2, hidden_size))
    b1 = np.zeros((1, hidden_size))
    w2 = rng.normal(0.0, 0.5, (hidden_size, 1))
    b2 = np.zeros((1, 1))

    losses = []
    for _ in range(epochs):
        hidden = np.tanh(x @ w1 + b1)
        logits = hidden @ w2 + b2
        probabilities = 1.0 / (1.0 + np.exp(-np.clip(logits, -30.0, 30.0)))
        probabilities = probabilities * 0.998 + 0.001

        loss = -np.mean(y * np.log(probabilities) + (1 - y) * np.log(1 - probabilities))
        losses.append(float(loss))

        grad_logits = (probabilities - y) / (y.size)
        grad_w2 = hidden.T @ grad_logits
        grad_b2 = grad_logits.sum(axis=0, keepdims=True)
        grad_hidden = grad_logits @ w2.T
        grad_hidden *= 1 - hidden * hidden
        grad_w1 = x.T @ grad_hidden
        grad_b1 = grad_hidden.sum(axis=0, keepdims=True)

        w2 -= learning_rate * grad_w2
        b2 -= learning_rate * grad_b2
        w1 -= learning_rate * grad_w1
        b1 -= learning_rate * grad_b1

    hidden = np.tanh(x @ w1 + b1)
    probabilities = 1.0 / (1.0 + np.exp(-(hidden @ w2 + b2)))
    predictions = (probabilities >= 0.5).astype(int).reshape(-1).tolist()
    return {"w1": w1, "b1": b1, "w2": w2, "b2": b2, "predictions": predictions, "losses": losses}
