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
4. Empty convex polygons: Project Euler 252.
5. Physics-constrained optimization: Project Euler 607.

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

Recommended progression:

- MLP -> gridworld -> adversarial classifier -> tiny transformer.
- Use small deterministic implementations and brute-force baselines before frameworks.
- Record training curves, held-out data, seed sensitivity, and failure modes.
