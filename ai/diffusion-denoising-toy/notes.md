# Gaussian Diffusion and Denoising Toy

## Introduction

This dependency-free exercise demonstrates additive Gaussian noise and exact
Gaussian denoising with an analytically known prior.

## Use-Case Story

A learner corrupts simple one-dimensional samples with Gaussian noise, then
uses the known data distribution to inspect how reverse denoising works.

## Problem Statement

- **Inputs / data:** One-dimensional Gaussian data parameters and an additive noise schedule.
- **Required result / objective:** Denoise an observation or sample an exact reverse Gaussian chain.
- **Constraints / evaluation criteria:** Use the known Gaussian prior; this is not a learned image model.

This dependency-free exercise demonstrates additive Gaussian noise, denoising
error, and an exact reverse chain when the 1D data distribution is known to be
Gaussian. It is an analytic reference, not a trained neural diffusion model.

## Visualized

Let the data prior be `x ~ N(0, 1)` and the added noise standard deviation be
`0.5`. For observation `y = 2`, the posterior-mean estimate is
`(1 / (1 + 0.25)) * 2 = 1.6`: the noisy observation is shrunk toward the prior
mean. This is a deterministic denoising estimate; it is not a learned model
prediction.

## Helpers

- `forward_noise(x, sigma, rng)` adds zero-mean Gaussian noise.
- `linear_noise_schedule(steps, start, end)` returns an inclusive linear list;
  zero or negative steps return an empty list.
- `gaussian_parameters(samples)` returns population mean and standard deviation.
- `gaussian_denoise(y, noise_std, data_mean, data_std)` returns the exact
  Gaussian posterior mean. It shrinks a noisy observation toward the prior
  mean according to the ratio of data variance to total variance.
- `sample_reverse_gaussian(mean, std, schedule, rng)` starts from the analytic
  noised marginal and samples conditional reverse steps. Its output follows
  the target Gaussian in distribution (up to sampling variation).
- `denoising_error` computes mean squared error and rejects length mismatch.

```python
import random
from solution import gaussian_denoise, sample_reverse_gaussian

estimate = gaussian_denoise(2.0, noise_std=0.5, data_mean=0.0, data_std=1.0)
sample = sample_reverse_gaussian(0.0, 1.0, [0.1, 0.3, 0.5], random.Random(4))
```

Run focused tests from the repository root with
`pytest ai/diffusion-denoising-toy/test_solution.py`.

## Scope and limitations

The reverse process uses the known prior mean and variance; it does not learn
noise predictions, use a neural network, or represent non-Gaussian/multimodal
data. Noise entries are independent additive standard deviations. This makes
the module useful for checking the direction and variance arithmetic, but not
for claims about generated image quality.
