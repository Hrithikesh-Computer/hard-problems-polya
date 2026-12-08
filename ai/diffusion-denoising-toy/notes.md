# Diffusion/Denoising Toy Model

- Platform / link: Own generative AI mini-project
- Difficulty: Advanced generative modeling

## Introduction

The task is: Learn to reverse a gradual noise process and sample a simple distribution.

## Use-Case Story

A researcher starts with simple samples, gradually adds noise, and trains a small model to reverse that process. The toy experiment makes it possible to inspect how repeated denoising can turn random noise into plausible samples.

## Problem Statement

- **Inputs / data:** Samples from a one-dimensional target and a Gaussian noising schedule.
- **Required result / objective:** Learn to reverse a gradual noise process and sample a simple distribution.
- **Constraints / evaluation criteria:** Compare denoising loss, sample quality, variance schedule, and reverse-step count.

## Understand

- Unknown: Learn to reverse a gradual noise process and sample a simple distribution.
- Given: Samples from a one-dimensional target and a Gaussian noising schedule.
- Conditions: Compare denoising loss, sample quality, variance schedule, and reverse-step count.
- Edge cases: zero variance, too-large step, incorrect noising/denoising direction, collapsed samples.

## Plan

- Simplest case: Gaussian target with known mean and variance.
- Brute force: grid search over mean/variance estimates.
- Key insight: Training a denoiser at many noise levels approximates the gradient of the data log-density.
