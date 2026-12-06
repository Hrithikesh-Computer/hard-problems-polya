import math


def tanh(value: float) -> float:
    return math.tanh(value)


def rnn_step(
    token_vector: list[float],
    hidden: list[float],
    input_weights: list[list[float]],
    recurrent_weights: list[list[float]],
    bias: list[float],
) -> list[float]:
    hidden_size = len(hidden)
    input_size = len(token_vector)
    return [
        tanh(
            sum(token_vector[i] * input_weights[i][j] for i in range(input_size))
            + sum(hidden[i] * recurrent_weights[i][j] for i in range(hidden_size))
            + bias[j]
        )
        for j in range(hidden_size)
    ]


def rnn_sequence(sequence: list[list[float]], hidden_size: int, seed: int = 0) -> list[list[float]]:
    import random

    rng = random.Random(seed)
    input_size = len(sequence[0]) if sequence else 0
    input_weights = [[rng.uniform(-0.1, 0.1) for _ in range(hidden_size)] for _ in range(input_size)]
    recurrent_weights = [[rng.uniform(-0.1, 0.1) for _ in range(hidden_size)] for _ in range(hidden_size)]
    bias = [0.0] * hidden_size
    hidden = [0.0] * hidden_size
    states = []
    for token in sequence:
        hidden = rnn_step(token, hidden, input_weights, recurrent_weights, bias)
        states.append(hidden[:])
    return states
