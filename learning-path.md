# Learning Path

Work in this order; do not move to the next stage until you can explain the invariant and pass random stress tests.

## 1. Foundations

1. Merge and partition search: LeetCode 4.
2. Fenwick reconstruction: Codeforces 1208D.
3. Convex hull: geometry monotonic-chain and Kattis Convex Hull.
4. Rerooting trees: LeetCode 2581.

## 2. Advanced data structures and graphs

1. Segment tree range chmin: Codeforces 1439C.
2. SCC and reachability bitsets: CSES Reachability Queries.
3. Offline rollback DSU: CSES Dynamic Connectivity.
4. Half-plane intersection: exact rational geometry.

## 3. Number theory and optimization

1. Pell equations: Project Euler 66.
2. Convex quadratic path geometry: Kattis Joint Jog Jam.
3. Geometric median: LeetCode 1515.
4. Empty convex polygons: practice on a problem whose solution is allowed to be public.
5. Physics-constrained optimization: use a public algorithm problem or a private local mini-project.

## 4. Numerical computing

1. RK4 and symplectic integrators.
2. Double-pendulum energy diagnostics.
3. Lorenz chaos and sensitivity.
4. Poisson finite differences and iterative solvers.

## 5. Data science

1. Seasonal-naive forecasting.
2. Rolling-origin cross-validation.
3. Cylindrical event features and graph baselines.
4. Metric-matched error analysis.

## 6. Out-of-the-box cross-disciplinary track

1. Minimum enclosing circle: randomized incremental geometry.
2. N-body symplectic mini-project: conservation and step-size convergence.
3. Random-walk hitting times: exact recurrences plus Monte Carlo validation.
4. Causal uplift simulation: counterfactual learner and uplift curves.
5. Adversarial validation: distribution-shift diagnosis.
6. PID pendulum: control stability and actuator saturation.
7. Hash-fingerprint design: universal hashing and collision bounds.

For these projects, record the model assumptions and uncertainty explicitly. Out-of-the-box problems should be validated with both an analytic/simpler case and an independent numerical or brute-force method.

For every problem, complete this sequence: small example, simple special case, failed idea, brute force, invariant, proof, implementation, stress test, re-solve, pattern link.

## 7. Artificial intelligence and deep learning track

1. MLP from scratch on XOR: derive forward propagation, backpropagation, and hidden representations.
2. Reinforcement learning gridworld: Bellman equations, value iteration, Q-learning, and stochastic policies.
3. Tiny transformer copy task: scaled dot-product attention, causal masking, positional routing, and length generalization.
4. Adversarial neural network: FGSM/PGD attacks, adversarial training, and empirical robustness.

### 7A. Neural-network foundations

1. MLP from scratch: XOR.
2. CNN from scratch: convolution, stride, padding, and pooling.
3. RNN from scratch: recurrent state and backpropagation through time.
4. Tiny GAN: minimax optimization and mode-collapse diagnostics.
5. Graph neural network: permutation-invariant message passing.
6. Diffusion toy: forward noise and reverse denoising.

### 7B. AI systems and optimization

1. Tiny transformer: copy, retrieve, sort, and length-generalization tasks.
2. Bayesian hyperparameter optimization: surrogate and acquisition models.
3. Neural architecture search: Pareto accuracy/cost tradeoffs.
4. Reinforcement-learning gridworld: exact Bellman baselines before deep RL.

### 7C. Responsible and robust AI

1. Adversarial neural network: FGSM and PGD.
2. Model calibration and fairness: reliability plus group-error analysis.
3. Data poisoning/backdoor detection: anomaly and retraining checks.
4. Sparse feature interpretability: fidelity and perturbation stability.

### 7D. Kaggle AI direction

1. Toxic-comment classification: TF-IDF, character features, transformer.
2. Deepfake detection: subject-wise split and temporal aggregation.
3. RSNA pneumonia detection: subject-level split and localization metric.
4. AI Mathematical Olympiad: verifier-guided answer/proof ranking.

Recommended progression:

- MLP -> gridworld -> adversarial classifier -> tiny transformer.
- Use small deterministic implementations and brute-force baselines before frameworks.
- Record training curves, held-out data, seed sensitivity, and failure modes.
- MLP -> CNN -> RNN -> transformer.
- Gridworld -> adversarial classifier -> robust RL.
- Kaggle baseline -> leakage check -> adversarial validation -> error analysis.

### 8. Framework implementation track

1. Recreate XOR in NumPy and PyTorch; compare gradients and seeds.
2. Add a tiny CNN and held-out image split.
3. Add a tiny transformer copy task with causal masking.
4. Run five-seed sweeps, save checkpoints, and create benchmark reports.
5. Prepare and validate Kaggle-compatible CSV submissions.

Use `.venv` with Python 3.12 for reproducible framework experiments.
