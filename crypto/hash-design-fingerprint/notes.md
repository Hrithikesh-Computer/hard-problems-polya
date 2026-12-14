# Hash-Fingerprint Design

- Platform / link: Own out-of-box cryptographic reasoning exercise
- Difficulty: Intermediate cryptography concepts

## Introduction

The task is: When a toy hash or fingerprint can separate a set of inputs with acceptable collision risk.

## Use-Case Story

A storage service uses short fingerprints to quickly compare many records. Before relying on them for deduplication, an engineer estimates how often distinct records collide as the collection grows and the fingerprint width changes.

## Problem Statement

- **Inputs / data:** Object count and number of possible fingerprint values.
- **Required result / objective:** An approximate collision probability under independent uniform outputs.
- **Constraints / evaluation criteria:** This is a birthday approximation, not a hash function or adversarial collision guarantee.

## Visualized

With `n = 3` objects and `M = 10` possible fingerprints, the birthday
approximation gives `1 - exp(-3*2/(2*10)) = 1 - exp(-0.3) ≈ 0.259`.
This is an approximate chance of at least one collision under independent
uniform outputs, not the exact probability or a security guarantee.

## Understand

- Unknown: The approximate collision risk for the selected count and output size.
- Given: Object count and output-space size.
- Edge cases: adversarial collisions, repeated strings, modular bias.

## Plan

- Simpler case: 32-bit modular hash on a small domain.
- Brute force: enumerate small universes and count collisions.
- Key insight: Under independent uniform outputs, the birthday approximation estimates collision risk from the number of items and output values; this is not a cryptographic security guarantee.

## Verified behavior and limits

- `collision_probability(n, output_values)` computes the birthday/Poisson approximation `1 - exp(-n*(n-1)/(2*output_values))`; it is not the exact finite occupancy probability and assumes independent uniform outputs. It does not model an adversary or evaluate a cryptographic hash.
- `count_collisions` reduces integer inputs modulo a positive modulus and counts each item after the first in an already occupied bucket. This is excess colliding items, not the number of colliding pairs.
- Negative item counts, nonpositive output-space sizes, and nonpositive moduli are rejected. Focused tests check small values, repeated buckets, and invalid arguments (`pytest crypto/hash-design-fingerprint/test_solution.py`).
