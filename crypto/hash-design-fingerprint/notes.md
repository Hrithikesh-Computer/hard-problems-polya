# Hash-Fingerprint Design

- Platform / link: Own out-of-box cryptographic reasoning exercise
- Difficulty: Intermediate cryptography concepts

## Understand

- Unknown: When a toy hash or fingerprint can separate a set of inputs with acceptable collision risk.
- Given: Universe size, expected number of objects, and output width.
- Edge cases: adversarial collisions, repeated strings, modular bias.

## Plan

- Simpler case: 32-bit modular hash on a small domain.
- Brute force: enumerate small universes and count collisions.
- Key insight: Randomized universal hashing bounds collision probability by 1/m, independent of adversarial input distribution.
