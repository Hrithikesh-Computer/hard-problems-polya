# Tiny GAN: Synthetic 1D Images

- Platform / link: Own adversarial deep-learning project
- Difficulty: Advanced generative modeling

## Introduction

The task is: Train a generator and discriminator in a zero-sum learning process.

## Use-Case Story

A designer needs many tiny synthetic patterns for a prototype but has only a small set of examples. A generator proposes patterns while a discriminator learns to tell generated examples from the real ones.

## Problem Statement

- **Inputs / data:** Simple 1D toy distributions instead of full image datasets.
- **Required result / objective:** Train a generator and discriminator in a zero-sum learning process.
- **Constraints / evaluation criteria:** Stabilize oscillation, mode collapse, discriminator overconfidence, and sample diversity.

## Understand

- Unknown: Train a generator and discriminator in a zero-sum learning process.
- Given: Simple 1D toy distributions instead of full image datasets.
- Conditions: Stabilize oscillation, mode collapse, discriminator overconfidence, and sample diversity.
- Edge cases: mode collapse, constant noise, degenerate discriminator, no validation data.

## Plan

- Simplest case: Generator and discriminator for a mixture of two scalars.
- Brute force: Grid search over generator parameters.
- Key insight: Alternating gradients solve a non-convex minimax game, so distribution checks are essential beyond discriminator loss.
