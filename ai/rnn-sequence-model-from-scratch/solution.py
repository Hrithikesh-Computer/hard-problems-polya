import math
import random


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
    if hidden_size <= 0:
        raise ValueError("hidden_size must be positive")
    rng = random.Random(seed)
    input_size = len(sequence[0]) if sequence else 0
    if any(len(token) != input_size for token in sequence):
        raise ValueError("all tokens must have the same vector size")
    input_weights = [[rng.uniform(-0.1, 0.1) for _ in range(hidden_size)] for _ in range(input_size)]
    recurrent_weights = [[rng.uniform(-0.1, 0.1) for _ in range(hidden_size)] for _ in range(hidden_size)]
    bias = [0.0] * hidden_size
    hidden = [0.0] * hidden_size
    states = []
    for token in sequence:
        hidden = rnn_step(token, hidden, input_weights, recurrent_weights, bias)
        states.append(hidden[:])
    return states


def _softmax(logits: list[float]) -> list[float]:
    maximum = max(logits)
    exponentials = [math.exp(value - maximum) for value in logits]
    total = sum(exponentials)
    return [value / total for value in exponentials]


def train_next_token(
    sequence: list[int],
    hidden_size: int = 8,
    epochs: int = 1000,
    learning_rate: float = 0.1,
    seed: int = 0,
) -> dict:
    """Train a vanilla one-hot RNN with full-sequence backpropagation through time.

    The sequence is treated as a repeating stream: the final token's target is
    the first token. This makes tiny cyclic examples usable without external data.
    """
    if not sequence:
        raise ValueError("sequence must not be empty")
    if hidden_size <= 0 or epochs <= 0 or learning_rate <= 0:
        raise ValueError("hidden_size, epochs, and learning_rate must be positive")
    if any(not isinstance(token, int) or token < 0 for token in sequence):
        raise ValueError("tokens must be non-negative integers")
    vocabulary_size = max(sequence) + 1
    rng = random.Random(seed)

    def matrix(rows: int, columns: int, scale: float) -> list[list[float]]:
        return [[rng.uniform(-scale, scale) for _ in range(columns)] for _ in range(rows)]

    input_weights = matrix(vocabulary_size, hidden_size, 0.2)
    recurrent_weights = matrix(hidden_size, hidden_size, 0.2)
    output_weights = matrix(hidden_size, vocabulary_size, 0.2)
    hidden_bias = [0.0] * hidden_size
    output_bias = [0.0] * vocabulary_size
    losses = []
    length = len(sequence)

    for _ in range(epochs):
        hidden_states = []
        previous_states = []
        logits_by_step = []
        hidden = [0.0] * hidden_size
        for token in sequence:
            previous_states.append(hidden)
            hidden = [
                math.tanh(
                    input_weights[token][column]
                    + sum(hidden[row] * recurrent_weights[row][column] for row in range(hidden_size))
                    + hidden_bias[column]
                )
                for column in range(hidden_size)
            ]
            hidden_states.append(hidden)
            logits_by_step.append(
                [
                    sum(hidden[row] * output_weights[row][column] for row in range(hidden_size)) + output_bias[column]
                    for column in range(vocabulary_size)
                ]
            )

        probabilities = [_softmax(logits) for logits in logits_by_step]
        loss = (
            -sum(math.log(max(probabilities[index][sequence[(index + 1) % length]], 1e-15)) for index in range(length))
            / length
        )
        losses.append(loss)

        grad_input = [[0.0] * hidden_size for _ in range(vocabulary_size)]
        grad_recurrent = [[0.0] * hidden_size for _ in range(hidden_size)]
        grad_output = [[0.0] * vocabulary_size for _ in range(hidden_size)]
        grad_hidden_bias = [0.0] * hidden_size
        grad_output_bias = [0.0] * vocabulary_size
        next_hidden_gradient = [0.0] * hidden_size

        for index in range(length - 1, -1, -1):
            target = sequence[(index + 1) % length]
            logits_gradient = probabilities[index][:]
            logits_gradient[target] -= 1.0
            logits_gradient = [gradient / length for gradient in logits_gradient]
            for row in range(hidden_size):
                for column in range(vocabulary_size):
                    grad_output[row][column] += hidden_states[index][row] * logits_gradient[column]
            for column in range(vocabulary_size):
                grad_output_bias[column] += logits_gradient[column]

            hidden_gradient = [
                next_hidden_gradient[row]
                + sum(output_weights[row][column] * logits_gradient[column] for column in range(vocabulary_size))
                for row in range(hidden_size)
            ]
            preactivation_gradient = [
                hidden_gradient[row] * (1.0 - hidden_states[index][row] ** 2) for row in range(hidden_size)
            ]
            token = sequence[index]
            for column in range(hidden_size):
                grad_input[token][column] += preactivation_gradient[column]
                grad_hidden_bias[column] += preactivation_gradient[column]
            for row in range(hidden_size):
                for column in range(hidden_size):
                    grad_recurrent[row][column] += previous_states[index][row] * preactivation_gradient[column]
            next_hidden_gradient = [
                sum(recurrent_weights[row][column] * preactivation_gradient[column] for column in range(hidden_size))
                for row in range(hidden_size)
            ]

        gradients = (
            grad_input,
            grad_recurrent,
            grad_output,
            [grad_hidden_bias],
            [grad_output_bias],
        )
        gradient_norm = math.sqrt(sum(value * value for group in gradients for row in group for value in row))
        scale = min(1.0, 5.0 / max(gradient_norm, 1e-12))
        for weights, gradient in (
            (input_weights, grad_input),
            (recurrent_weights, grad_recurrent),
            (output_weights, grad_output),
        ):
            for row in range(len(weights)):
                for column in range(len(weights[row])):
                    weights[row][column] -= learning_rate * scale * gradient[row][column]
        for bias, gradient in ((hidden_bias, grad_hidden_bias), (output_bias, grad_output_bias)):
            for index in range(len(bias)):
                bias[index] -= learning_rate * scale * gradient[index]

    predictions = []
    hidden = [0.0] * hidden_size
    for token in sequence:
        hidden = [
            math.tanh(
                input_weights[token][column]
                + sum(hidden[row] * recurrent_weights[row][column] for row in range(hidden_size))
                + hidden_bias[column]
            )
            for column in range(hidden_size)
        ]
        logits = [
            sum(hidden[row] * output_weights[row][column] for row in range(hidden_size)) + output_bias[column]
            for column in range(vocabulary_size)
        ]
        predictions.append(max(range(vocabulary_size), key=logits.__getitem__))
    return {
        "input_weights": input_weights,
        "recurrent_weights": recurrent_weights,
        "output_weights": output_weights,
        "hidden_bias": hidden_bias,
        "output_bias": output_bias,
        "predictions": predictions,
        "targets": [sequence[(index + 1) % length] for index in range(length)],
        "losses": losses,
    }
