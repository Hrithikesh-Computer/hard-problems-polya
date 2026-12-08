# CNN from Scratch: Filters and Forward Propagation

- Platform / link: Own AI mini-project
- Difficulty: Advanced deep learning foundations

## Introduction

The task is: Learn convolution, pooling, and receptive-field behavior without a neural framework.

## Use-Case Story

A learner wants to understand how an image model notices edges and shapes. They pass a small image through hand-built convolution filters and pooling steps, then inspect how those operations change its spatial representation.

## Problem Statement

- **Inputs / data:** Small grayscale images and a set of convolution kernels.
- **Required result / objective:** Learn convolution, pooling, and receptive-field behavior without a neural framework.
- **Constraints / evaluation criteria:** Implement stride, padding, pooling, feature-map dimensions, and output interpretation.

## Understand

- Unknown: Learn convolution, pooling, and receptive-field behavior without a neural framework.
- Given: Small grayscale images and a set of convolution kernels.
- Conditions: Implement stride, padding, pooling, feature-map dimensions, and output interpretation.
- Edge cases: Odd/even dimensions, zero padding, stride too large, empty pooling, kernel overflow.

## Plan

- Simplest case: 3x3 Sobel edge detection on a 5x5 image.
- Brute force: Fully enumerate every window and kernel sum.
- Key insight: Convolution transforms local neighborhoods; pooling provides translation tolerance but also loses spatial detail.
