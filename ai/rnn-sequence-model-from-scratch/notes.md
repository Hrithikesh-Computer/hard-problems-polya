# RNN Sequence Model from Scratch

- Platform / link: Own AI mini-project
- Difficulty: Advanced deep learning

## Introduction

The task is: Learn next-token/state transitions from a sequence using recurrent hidden state.

## Use-Case Story

A monitoring system receives events in order and wants to predict what comes next. A recurrent model carries a compact hidden state forward so earlier events can inform later predictions.

## Problem Statement

- **Inputs / data:** Text characters or synthetic integer sequences.
- **Required result / objective:** Learn next-token/state transitions from a sequence using recurrent hidden state.
- **Constraints / evaluation criteria:** Preserve state across time; compare vanilla RNN, GRU/LSTM-like gates, and exploding gradients.

## Understand

- Unknown: Learn next-token/state transitions from a sequence using recurrent hidden state.
- Given: Text characters or synthetic integer sequences.
- Conditions: Preserve state across time; compare vanilla RNN, GRU/LSTM-like gates, and exploding gradients.
- Edge cases: EOS, repeated symbols, sequence start, long dependency, empty sequence.

## Plan

- Simplest case: Reproduce the previous token.
- Brute force: n-gram lookup for bounded context.
- Key insight: Backpropagation through time applies the same recurrence repeatedly, causing vanishing or exploding gradients.
