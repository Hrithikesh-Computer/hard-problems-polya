---
platform: Own AI security/robustness project
difficulty: Advanced ML and AI security
tags: [adversarial-robustness, fgsm, pgd, machine-learning, ai-security]
hint_level: 3
hint_used: "Implemented in a dependency-free style; then checked sign direction, projection, and worst-case linear analysis against small examples."
review_date: 2026-12-10
---

# Adversarial Robustness of a Neural Network

- Date started: 2026-12-08 | Date solved: 2026-12-09 | Total time: approximately 2 hours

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
- **Success criterion:** The optimization objective is to increase cross-entropy or another model loss. The reported security metric is label misclassification. A higher loss does not necessarily imply a label flip.
- **Perturbation scale:** Inputs are normalized to $[0,1]$. For example, $8/255$ is approximately $0.03137$ in that scale.

## 2. Plan

- **Simplest special case:** A linear two-dimensional classifier.
- **Brute force:** Enumerate every combination of chosen offsets inside the tiny perturbation box.
- **Key insight:** Under a first-order approximation, moving each coordinate by $\epsilon \cdot \mathrm{sign}(g_i)$ gives the steepest increase of the loss subject to an $L_\infty$ bound.
- **Failed idea:** Arbitrarily changing only the largest numerical pixel. It is the pixel's gradient, not its magnitude, that determines loss direction.

### Adversarial trade-offs

A classifier may be accurate on clean data but fragile to high-loss inputs. Robust training can improve worst-neighbourhood accuracy, but usually trades off some clean accuracy and requires stronger attacks for reliable evaluation.

## 3. Carry Out

### Step 1: Validate the input

- $\epsilon$ must be finite and $\epsilon \geq 0$.
- $\alpha$ must be finite and $\alpha \geq 0$.
- `steps` must be an integer greater than or equal to zero.
- Every clean image value must be finite and in $[0,1]$.
- Reject out-of-range clean inputs. Clip only candidate adversarial images after applying a step or projection.

### Step 2: Implement FGSM

For each coordinate,

$$
x_i^{adv} = \mathrm{clip}_{[0,1]}\left(x_i + \epsilon \cdot \mathrm{sign}(g_i)\right).
$$

A positive derivative means loss rises when the pixel rises. A negative derivative means loss rises when the pixel falls. A zero derivative has no first-order preference; this implementation keeps the pixel unchanged.

### Step 3: Implement the PGD iteration

1. Start at the clean image, or use a random start for a stronger search.
2. Compute $g=\nabla_x L(x)$.
3. Apply $x \leftarrow x+\alpha\cdot\mathrm{sign}(g)$.
4. If `alpha` is omitted, use $\alpha=2.5\epsilon/\mathrm{steps}$.
5. Project coordinate-wise onto $[\max(0,x_i-\epsilon),\min(1,x_i+\epsilon)]$.
6. Repeat and track the iterate with the highest observed loss.

### Step 4: Train against adversarial examples

Adversarial training solves the min-max problem

$$
\min_{\theta}\mathbb{E}_{(x,y)}\left[
\max_{\|\delta\|_\infty \leq \epsilon} L(\theta,x+\delta,y)
\right]
$$

In practice, PGD supplies an approximate inner maximizer for each training batch, and the model parameters are updated to minimize loss on those perturbed examples. This can improve robust accuracy but may reduce clean accuracy, so both baselines must be reported.

### Step 5: Compare metrics

- Clean accuracy: fraction predicted correctly without attacks.
- Adversarial accuracy: fraction predicted correctly after attacks.
- Attack success: over samples that were correct before the attack, fraction whose prediction flips after the attack.
- Confidence calibration: compare predicted confidence with observed correctness.
- **ECE:** Partition predicted confidence into equal-width bins, weight each bin by its fraction of samples, and sum the absolute difference between bin accuracy and mean confidence. Report ECE on clean and attacked inputs.

### Step 6: Use analytic and brute-force checks

For logistic regression $f(x)=w^Tx+b$, the exact worst-case absolute change in the logit within an unrestricted $L_\infty$ box is

$$
\max_{\|\delta\|_\infty \leq \epsilon}|w^T\delta|=\epsilon\|w\|_1.
$$

The sign vector $\mathrm{sign}(w)$ reaches this bound. Pixel clipping can reduce the reachable change but cannot increase it.

Dense brute force is useful for tiny toy inputs. Enumerating offsets such as $\{-1,0,+1\}$ samples the box but does not exhaust it. It is therefore a grid lower-bound check for nonlinear models. For a linear model, the feasible coordinate interval is $[\max(0,x_i-\epsilon),\min(1,x_i+\epsilon)]$, and checking its vertices is exact because a linear function attains its maximum over a box at a vertex.

## 4. Look Back

- **Seen this before:** Related to constrained optimization, gradient descent, and projection onto an intersection of sets.
- **Related problem solved:** None yet. An applicable repository example is `geometry/half-plane-intersection`, but it has not been used as a direct solution.
- **Stress test passed:** Yes. The focused suite covers direction, clipping, PGD bounds, zero steps, invalid inputs, brute-force comparison, and metric denominators. A seeded 500-case random feasibility stress test also checks FGSM and PGD stay within the $[0,1]^n$ pixel box and $\epsilon$-sized $L_\infty$ box.
- **Certified robustness:** An empirical $L_\infty$ result is not a certificate. Formal verification or a certified training method is required to prove robustness over the entire permitted region.
- **Why FGSM is correct:** Its sign-gradient direction maximizes the linear approximation $g^T\Delta x$ under $\|\Delta x\|_\infty \leq \epsilon$. It is exactly optimal for a loss linear in the input and otherwise only a first-order approximation.
- **Why PGD is correct:** Every step follows a local first-order direction and projects into both the pixel box and the original-image epsilon box. It remains feasible but does not guarantee a global loss maximum.
- **Time complexity:** FGSM uses one forward-and-backward gradient evaluation plus $O(n)$ coordinate work. PGD uses `steps` forward-and-backward passes plus $O(n)$ projection work. Dense brute force is $O(k^n)$ for $k$ offsets per coordinate.
- **Space complexity:** FGSM and PGD use $O(n)$ additional storage; brute force can use $O(n)$ with an iterator.
- **Alternative solutions:** Linear-model closed-form analysis, direct convex optimization, random-restart PGD, zero-th-order attacks, and certified verification methods.
- **Guard against false confidence:** Repeat PGD with more steps and random starts, compare with a different attack family, and inspect a diverse set of initially correct samples. A small accuracy drop can arise from gradient masking.
- **Key insight in ONE sentence:** First-order attacks approximate the worst bounded input by gradient sign, repeated projected steps, and a best-iterate check.
- **What blocked learning:** Confusing epsilon with image intensity scale, forgetting $[0,1]$ clipping, and treating a weak empirical attack as a robustness certificate.
- **Re-solve dates:** +1 week / +1 month / +3 months

## Worked Example

For $x=(0.5,0.5)$, $g=(1,-1)$, and $\epsilon=0.1$:

1. The first coordinate has positive gradient: add $0.1$.
2. The second coordinate has negative gradient: subtract $0.1$.
3. Clip to $[0,1]$, and also enforce $\|x-x_0\|_\infty\leq0.1$.
4. The result is $(0.6,0.4)$.

The implementation should pass the direct FGSM test, then reject a PGD point outside either permitted interval.

## Experimental Results

No neural-network training benchmark has been run in this dependency-free implementation yet. Add a held-out test table before marking robust overfitting as checked:

| Model / evaluation | Clean accuracy | FGSM accuracy | PGD accuracy | Attack success | ECE |
|---|---:|---:|---:|---:|---:|
| Baseline, clean/adversarial | Not measured; dependency-free toy has no trained dataset | Not measured | Not measured | Not measured | Not measured |
| Adversarial-trained, clean/adversarial | Not measured; requires a held-out image dataset and framework training loop | Not measured | Not measured | Not measured | Not measured |

Evaluate with a held-out set and an attack not used for training. Report for every row:

- Dataset and held-out split size
- Fixed epsilon in normalized $[0,1]$ units
- FGSM epsilon, PGD step size, steps, and random restarts
- Random seed and number of independent runs

### Synthetic local benchmark

`python ai/adversarial-neural-network/benchmark.py` runs a dependency-free,
seeded 500-sample linear-classifier benchmark. It reports clean, FGSM, and PGD
accuracy plus flip rates. This is a reproducible toy baseline, not evidence of
real-world robustness or held-out neural-network performance.
