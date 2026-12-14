# CNN Filters from Scratch

## Introduction

The project demonstrates how convolution-style filters and pooling transform
small grayscale images without relying on a neural-network framework.

## Use-Case Story

A learner can apply a hand-built edge filter, inspect the resulting feature
map, and see how max pooling reduces its spatial dimensions.

## Problem Statement

Given a small grayscale matrix and a filter kernel, compute a feature map with
configurable stride and zero padding, then optionally apply valid max pooling.
The implementation should make output dimensions and edge behavior explicit.

- **Inputs / data:** Small grayscale image matrices and filter kernels.
- **Required result / objective:** A feature map and optional pooled output.
- **Constraints / evaluation criteria:** Correct stride, zero-padding dimensions, and valid pooling windows.

This project applies a filter and max pooling to small grayscale matrices using
plain Python lists. No image dataset or neural-network framework is required.

## Visualized

For cross-correlation with kernel `[[1, 0], [0, -1]]` and no padding, the image
`[[1, 2, 0], [3, 4, 1], [0, 2, 5]]` produces:

```text
top-left:  1*1 + 2*0 + 3*0 + 4*(-1) = -3
top-right: 2*1 + 0*0 + 4*0 + 1*(-1) =  1
bottom-left: 3*1 + 4*0 + 0*0 + 2*(-1) = 1
bottom-right: 4*1 + 1*0 + 2*0 + 5*(-1) = -1

feature map = [[-3, 1], [1, -1]]
```

With `max_pool(size=2, stride=2)`, that single valid window returns `1`.
The kernel is used as written; it is not flipped.

## Operations

`convolve2d(image, kernel, stride=1, padding=0)` computes the CNN convention of
**cross-correlation** (the kernel is not flipped). Padding adds zeros on all
sides; output windows that do not fit at the bottom/right are discarded. The
output size per axis is `floor((input + 2 * padding - kernel) / stride) + 1`.

`max_pool(image, size=2, stride=2)` takes the maximum of each valid square
window. Any incomplete window at the bottom or right is ignored. Both functions
reject empty/ragged matrices, invalid parameters, and kernels/windows that do
not fit.

```python
from solution import convolve2d, max_pool

image = [[0.0, 1.0, 0.0], [0.0, 1.0, 0.0], [0.0, 1.0, 0.0]]
vertical_edge = [[1.0, 0.0, -1.0]] * 3
features = convolve2d(image, vertical_edge, padding=1)
pooled = max_pool(features, size=2, stride=2)
```

Run focused tests from the repository root with
`pytest ai/cnn-from-scratch-filters/test_solution.py`.

## Scope and limitations

These are single-channel, single-filter operations: there are no trainable
weights, activation functions, batching, gradients, or automatic padding
choices. The implementation is intended for inspectable toy matrices, not
performance on full-sized images.
