# RNN Sequence Model from Scratch

- Platform / link: Own AI mini-project
- Difficulty: Advanced deep learning

## Understand

- Unknown: Learn next-token/state transitions from a sequence using recurrent hidden state.
- Given: Text characters or synthetic integer sequences.
- Conditions: Preserve state across time; compare vanilla RNN, GRU/LSTM-like gates, and exploding gradients.
- Edge cases: EOS, repeated symbols, sequence start, long dependency, empty sequence.

## Plan

- Simplest case: Reproduce the previous token.
- Brute force: n-gram lookup for bounded context.
- Key insight: Backpropagation through time applies the same recurrence repeatedly, causing vanishing or exploding gradients.
