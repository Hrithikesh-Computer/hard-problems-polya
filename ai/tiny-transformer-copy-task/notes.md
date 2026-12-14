# Tiny Transformer: Sequence Copying

- Platform / link: Own AI mini-project
- Difficulty: Advanced deep learning

## Introduction

The task is: Learn a neural sequence-to-sequence model that copies discrete tokens without access to a direct lookup table.

## Use-Case Story

A sequence model is given a short list of token IDs and must reproduce it exactly. Testing longer sequences and repeated tokens reveals whether attention learned positional copying rather than memorizing examples.

## Problem Statement

- **Inputs / data:** Random token sequences and corresponding copied outputs.
- **Required result / objective:** Learn a neural sequence-to-sequence model that copies discrete tokens without access to a direct lookup table.
- **Constraints / evaluation criteria:** Characterize length generalization, attention behavior, gradient stability, and overfitting.

## Visualized

For input token sequence `[2, 0, 3]`, the supervised copy target is also
`[2, 0, 3]`. A sequence-to-sequence model succeeds on this example only if its
predicted token at each output position matches the corresponding input token.
Testing a longer sequence than those used in training is a separate
length-generalization check, not implied by copying this short sample.

## 1. Understand

- Unknown: Learn a neural sequence-to-sequence model that copies discrete tokens without access to a direct lookup table.
- Given: Random token sequences and corresponding copied outputs.
- Conditions: Characterize length generalization, attention behavior, gradient stability, and overfitting.
- Small example: `[3,1,4] -> [3,1,4]`.
- Edge cases: Repeated tokens, empty sequence, unseen length, shifted start/end tokens.

## 2. Plan

- Simplest special case: Copy one token with one attention head.
- Brute force: Training-free nearest-token lookup as a baseline.
- Key insight: A causal attention mechanism can route each output position to the matching input position, while positional embeddings preserve ordering.

## 3. Carry Out

- Implement the data generator, token embeddings, scaled dot-product attention, feed-forward block, autoregressive masking, backpropagation, and training loop.
- Compare repeated-head, one-layer, and multi-layer behavior.
- Code: `solution.py`; brute force: `brute.py`

## 4. Look Back

- Stress tests: exact match on all generated sequences, held-out lengths, repeated tokens.
- Checks: loss decreases, gradient norms finite, attention is interpretable, baseline is beaten outside training lengths.
