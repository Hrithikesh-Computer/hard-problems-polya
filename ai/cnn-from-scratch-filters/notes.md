# CNN from Scratch: Filters and Forward Propagation

- Platform / link: Own AI mini-project
- Difficulty: Advanced deep learning foundations

## Understand

- Unknown: Learn convolution, pooling, and receptive-field behavior without a neural framework.
- Given: Small grayscale images and a set of convolution kernels.
- Conditions: Implement stride, padding, pooling, feature-map dimensions, and output interpretation.
- Edge cases: Odd/even dimensions, zero padding, stride too large, empty pooling, kernel overflow.

## Plan

- Simplest case: 3x3 Sobel edge detection on a 5x5 image.
- Brute force: Fully enumerate every window and kernel sum.
- Key insight: Convolution transforms local neighborhoods; pooling provides translation tolerance but also loses spatial detail.
