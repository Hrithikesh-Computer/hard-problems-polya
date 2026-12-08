# Hash-Fingerprint Design

- Platform / link: Own out-of-box cryptographic reasoning exercise
- Difficulty: Intermediate cryptography concepts

## Introduction

The task is: When a toy hash or fingerprint can separate a set of inputs with acceptable collision risk.

## Use-Case Story

A storage service uses short fingerprints to quickly compare many records. Before relying on them for deduplication, an engineer estimates how often distinct records collide as the collection grows and the fingerprint width changes.

## Problem Statement

- **Inputs / data:** Universe size, expected number of objects, and output width.
- **Required result / objective:** When a toy hash or fingerprint can separate a set of inputs with acceptable collision risk.
- **Constraints / evaluation criteria:** Exact limits, assumptions, and evaluation criteria are not recorded in this note; verify them against the linked source before implementation.

## Understand

- Unknown: When a toy hash or fingerprint can separate a set of inputs with acceptable collision risk.
- Given: Universe size, expected number of objects, and output width.
- Edge cases: adversarial collisions, repeated strings, modular bias.

## Plan

- Simpler case: 32-bit modular hash on a small domain.
- Brute force: enumerate small universes and count collisions.
- Key insight: Randomized universal hashing bounds collision probability by 1/m, independent of adversarial input distribution.
