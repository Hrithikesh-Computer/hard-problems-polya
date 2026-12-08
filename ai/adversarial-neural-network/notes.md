# Adversarial Robustness of a Neural Network

- Platform / link: Own AI security/robustness project
- Difficulty: Advanced ML and AI security

## Introduction

This problem asks how to test and improve a small image classifier against tiny pixel changes. An allowed perturbation radius is the bound on how far each pixel may move, measured with the $L_\infty$ norm.

The project uses simplified, dependency-free implementations so the attack mechanics can be understood before using a framework such as PyTorch or TensorFlow.

## Use-Case Story

A factory engineer uses an image classifier to sort acceptable and damaged products. A damaged item should remain damaged even if lighting or a camera sensor changes every pixel a little. We need to find whether a bounded perturbation changes the prediction and to train the classifier against such examples.

## Problem Statement

- **Inputs / data:** A clean image $x \in [0,1]^n$, a loss gradient $\nabla_x L$, and an $L_\infty$ radius $\epsilon$.
- **Required result / objective:** Implement first-order adversarial attacks and understand their relationship to robust training.
- **Constraints / evaluation criteria:** Every attacked pixel stays in $[0,1]$ and within $\epsilon$ of the original image. Compare clean accuracy, adversarial accuracy, confidence calibration, and attack success.

## 1. Understand

- **Unknown:** Which bounded input perturbation maximizes the model loss and whether robust training can reduce that success.
- **Given:** The original image, its loss gradient, $\epsilon$, FGSM step size, PGD steps, and a small binary or multiclass classifier interface.
- **Condition:** FGSM and PGD are first-order approximations, not proof of global robustness.
- **In my own words:** Starting with a valid image, move in the input direction that makes the loss increase, while never leaving the image box or the allowed perturbation box.
- **Small example:** For $x=(0.5,0.5)$ and $g=(1,-1)$ with $\epsilon=0.1$, FGSM returns $(0.6,0.4)$.
- **Edge cases:** Empty images; negative or non-finite radii; mismatched image and gradient lengths; zero gradient; constant-pixel images; zero-step PGD; values already at boundaries.

## 2. Plan

- **Simplest special case:** A linear two-dimensional classifier.
- **Brute force:** Enumerate every combination of chosen offsets inside the tiny perturbation box.
- **Key insight:** Under a first-order approximation, moving each coordinate by $\epsilon \cdot \operatorname{sign}(g_i)$ gives the steepest increase of the loss subject to an $L_\infty$ bound.
- **Failed idea:** Arbitrarily changing only the largest numerical pixel. It is the pixel's gradient, not its magnitude, that determines loss direction.

### Adversarial trade-offs

A classifier may be accurate on clean data but fragile to high-loss inputs. Robust training can improve worst-neighbourhood accuracy, but usually trades off some clean accuracy and requires stronger attacks for reliable evaluation.

## 3. Carry Out

### Step 1: Validate the input

- Require image and gradient coordinates to have the same length.
- Require radii and step counts to be non-negative or positive according to the operation.
- Clip all values to $[0,1]$ and reject invalid finite values.

### Step 2: Implement FGSM

For each coordinate,

$$
x_i^{adv} = \operatorname{clip}_{[0,1]}\left(x_i + \epsilon \cdot \operatorname{sign}(g_i)\right).
$$

A positive derivative means loss rises when the pixel rises. A negative derivative means loss rises when the pixel falls. A zero derivative has no first-order preference; this implementation keeps the pixel unchanged.

### Step 3: Implement the PGD iteration

1. Start at the clean image.
2. Compute the loss gradient at the current adversarial point.
3. Take an FGSM-sized step toward higher loss.
4. Project back into the intersection of $[0,1]^n$ and the $L_\infty$ box $[x_i-\epsilon,x_i+\epsilon]$.
5. Repeat for the requested number of steps.

### Step 4: Brute-force the tiny case

For small inputs, enumerate candidate offsets with `itertools.product`. Apply each offset scaled by $\epsilon$, clip each coordinate to $[0,1]$, and run the predictor. Dense brute force is a verification tool, not a scalable solution.

### Step 5: Compare metrics

- Clean accuracy: fraction predicted correctly without attacks.
- Adversarial accuracy: fraction predicted correctly after attacks.
- Attack success: fraction where an initially correct prediction becomes incorrect.
- Confidence calibration: compare predicted confidence with observed correctness.

## 4. Look Back

- **Why FGSM is correct:** Its sign-gradient direction maximizes the first-order linear approximation $g^T\Delta x$ under $\|\Delta x\|_\infty \leq \epsilon$.
- **Why PGD is correct:** Each step increases a local first-order approximation, and projection guarantees every returned point remains feasible.
- **Time complexity:** FGSM is $O(n)$. PGD is $O(steps \cdot n)$ plus gradient evaluation. Dense brute force is $O(k^n)$ for $k$ candidate offsets per coordinate.
- **Space complexity:** FGSM and PGD use $O(n)$ additional storage; brute force can use $O(n)$ with an iterator.
- **Alternative solutions:** Direct convex optimization for linear models, zero-th-order attacks, random-start PGD, or stronger certified methods.
- **Key insight in ONE sentence:** First-order attacks search a small bounded neighbourhood of the input, and PGD improves them by repeating gradient steps followed by strict projection.
- **What can block learning:** Confusing epsilon for a fraction of the perturbation box, forgetting pixel bounds, or comparing a weak attack as if it proved robustness.

## Worked Example

For $x=(0.5,0.5)$, $g=(1,-1)$, and $\epsilon=0.1$:

1. The first coordinate has positive gradient: add $0.1$.
2. The second coordinate has negative gradient: subtract $0.1$.
3. Clip to $[0,1]$, and also enforce $|x_i-x_{i,0}|\leq0.1$.
4. The result is $(0.6,0.4)$.

The implementation should pass the direct FGSM test, then reject a PGD point outside either permitted interval.
