# Tiny GAN for Synthetic 1D Samples

## Introduction

This project illustrates alternating generator and discriminator updates on
small synthetic scalar data using only the Python standard library.

## Use-Case Story

A learner can compare generated scalar samples with a toy target distribution
and inspect how alternating updates affect both networks.

## Problem Statement

- **Inputs / data:** A list of real scalar samples and seeded Gaussian noise.
- **Required result / objective:** Train an affine generator against a logistic discriminator.
- **Constraints / evaluation criteria:** Inspect loss histories and distribution distances; do not infer image quality.

This project includes a minimal alternating GAN loop and distribution checks
using only the Python standard library. The "image" scale is intentionally
reduced to a scalar so the update rules can be inspected.

## Visualized

For an affine generator `x = scale * z + shift`, take `scale = 2`, `shift = 1`,
and noise sample `z = -0.5`. The generated value is `x = 2(-0.5) + 1 = 0`.
If real samples are `[-1, 1]`, both real and generated values are scalar data
that the discriminator can score. A single such sample does not establish that
the generator matches the real distribution.

## Training

`train_toy_gan(real_samples, steps=500, learning_rate=0.01, batch_size=16,
seed=0)` trains an affine Gaussian-noise generator `x = scale * z + shift`
against a logistic discriminator that sees only the scalar sample. Each step
updates the discriminator with binary cross-entropy, then updates the generator
with the non-saturating objective. The result includes both parameter pairs and
the loss histories. A seed gives reproducible results.

`generator_attempt` samples from the learned affine mapping. `moment_distance`
compares means and variances, and `distribution_divergence` compares normalized
histograms (L1 distance; range is shared by the two sample sets).

```python
from solution import generator_attempt, train_toy_gan

training = train_toy_gan([-1.0, -0.8, 0.8, 1.0], steps=300, seed=2)
sample = generator_attempt(0.25, training["generator_parameters"])
```

Run focused tests from the repository root with
`pytest ai/gan-tiny-synthetic-images/test_solution.py`.

## Scope and limitations

This is not a full image GAN. An affine transform of one Gaussian cannot
represent multiple modes, arbitrary pixel structure, or complex data
distributions. The scalar discriminator is a deliberately weak linear
classifier, training can oscillate, and losses are not quality benchmarks.
Use synthetic examples only; no real-world/Kaggle result is implied.
