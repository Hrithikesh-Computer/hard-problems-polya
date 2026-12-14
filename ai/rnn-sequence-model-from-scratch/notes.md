# Vanilla RNN Sequence Model from Scratch

## Introduction

This project demonstrates recurrent hidden state and next-token learning with
small Python-list operations.

## Use-Case Story

A monitoring system receives a short stream of event IDs and learns to predict
the next event using information carried in its hidden state.

## Problem Statement

- **Inputs / data:** A short repeating sequence of non-negative integer token IDs.
- **Required result / objective:** A vanilla RNN that predicts each following token.
- **Constraints / evaluation criteria:** Backpropagate through the sequence and report loss and predictions.

The module contains a scalar `tanh` recurrent step, a deterministic random
forward pass, and a tiny next-token learner implemented with Python lists. No
corpus or external model dependency is needed.

## Visualized

For the repeating token sequence `[0, 1]`, each token's next-token target is
the following token, wrapping at the end: inputs `[0, 1]` have targets
`[1, 0]`. The hidden state carries information from one input step to the next,
and the training loss compares the model's softmax predictions with those
targets. This tiny pattern does not demonstrate general language ability.

## Forward pass and training

`rnn_step(token_vector, hidden, input_weights, recurrent_weights, bias)` computes
`tanh(x W_x + h W_h + b)`. `rnn_sequence` initializes small seeded weights and
returns one hidden vector per input token.

`train_next_token(token_ids, hidden_size=8, epochs=1000, learning_rate=0.1,
seed=0)` treats token IDs as one-hot vectors, predicts each following token,
and wraps the last target to the first token. It applies full-sequence
backpropagation through time with softmax cross-entropy, clips the combined
gradient norm, and returns learned weights, predictions, targets, and per-epoch
losses.

```python
from solution import train_next_token

model = train_next_token([0, 1], hidden_size=4, epochs=500, seed=3)
print(model["predictions"], model["targets"])
```

Run focused tests from the repository root with
`pytest ai/rnn-sequence-model-from-scratch/test_solution.py`.

## Scope and limitations

This is a small educational vanilla RNN, not a GRU/LSTM, text tokenizer, or
production trainer. The sequence is a single repeating stream; training does
not batch independent sequences, use validation data, or model end-of-sequence
tokens. Hidden size and training cost grow quadratically/cubically in small
matrix dimensions, so keep examples tiny.
