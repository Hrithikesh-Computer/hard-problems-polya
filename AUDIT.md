# Repository Audit

Audit date: 2026-12-15

## Scope and conclusion

- Tracked rows: 44
- Existing Project Euler folders above Problem #100: none
- Existing public Project Euler code above Problem #100: none
- Full `pytest` suite: passes
- Definition of solved: none of the tracked rows can currently be verified as
  solved because there is no independent re-solve evidence.

The old dashboard used `Implemented` or a solved date as a solved claim. That
overstated core algorithm work and side-project work. The current dashboard
changes are therefore necessary, but this audit is read-only and did not alter
tracker or implementation files.

## Legend

- `N` in a file column means that file is absent.
- `Pass` means the repository's existing test suite passed and the test file
  exists. A passing unit test is not automatically a randomized stress test.
- `Stress` means a randomized or differential test is present.
- `Solved` means all of the new repository definition is evidenced, including
  independent re-solve after one week. Until that evidence exists, it is `No`.

## Per-tracked-item audit

| # | Platform | Problem | Notes | Solution | Brute | Test | Stress test | Phase 4/key insight | Re-solved evidence | Solved | Dashboard flag |
|---:|---|---|---|---|---|---|---|---|---|---|---|
| 4 | LeetCode | Median of Two Sorted Arrays | Yes | Yes | Yes | Yes | Pass; randomized/differential | Yes / Yes | No | No | Overstated if "solved" |
| 66 | Project Euler | Diophantine Equation | Yes | Yes | Yes | Yes | No randomized evidence; unit suite passes | Yes / Yes | No | No | Overstated if "solved" |
| — | Kattis | Convex Hull | Yes | Yes | Yes | Yes | Pass; randomized/differential | Yes / Yes | No | No | Overstated if "solved" |
| 1208D | Codeforces | Restore Permutation | Yes | Yes | Yes | Yes | No randomized evidence; unit suite passes | Yes / Yes | No | No | Overstated if "solved" |
| ABC315G | AtCoder | Ai + Bj + Ck = X | Yes | Yes | Yes | Yes | Pass; randomized/differential | Yes / Yes | No | No | Overstated if "solved" |
| 2143 | CSES | Reachability Queries | Yes | Yes | Yes | Yes | Pass; randomized/differential | Yes / Yes | No | No | Overstated if "solved" |
| — | Geometry | Convex Hull Monotonic Chain | Yes | Yes | N | Yes | Not present; unit suite passes | Yes / Yes | No | No | Side project; not a core solve |
| — | Physics | Double Pendulum RK4 Step | Yes | Yes | N | Yes | Not present; unit suite passes | Yes / Yes | No | No | Side project; not a core solve |
| — | Kaggle | M5 Forecasting Accuracy | Yes | N | N | N | Not present | Yes / Yes | No | No | Attempt only, not solved |
| 1515 | LeetCode | Best Position for a Service Centre | Yes | Yes | Yes | Yes | No randomized evidence; unit suite passes | Yes / Yes | No | No | Overstated if "solved" |
| 2581 | LeetCode | Count Number of Possible Root Nodes | Yes | Yes | Yes | Yes | Pass; randomized/differential | Yes / Yes | No | No | Overstated if "solved" |
| 1439C | Codeforces | Greedy Shopping | Yes | Yes | Yes | Yes | Pass; randomized/differential | Yes / Yes | No | No | Overstated if "solved" |
| 2133 | CSES | Dynamic Connectivity | Yes | Yes | Yes | Yes | Pass; randomized/differential | Yes / Yes | No | No | Overstated if "solved" |
| — | Kattis | Joint Jog Jam | Yes | Yes | N | Yes | Not present; unit suite passes | Yes / Yes | No | No | Overstated if "solved" |
| — | Geometry | Half-Plane Intersection | Yes | Yes | N | Yes | Not present; unit suite passes | Yes / Yes | No | No | Side project; not a core solve |
| — | Physics | Lorenz System and Chaos | Yes | Yes | N | Yes | Not present; unit suite passes | Yes / Yes | No | No | Side project; not a core solve |
| — | Physics | 1D Poisson: Jacobi vs Conjugate Gradient | Yes | Yes | N | Yes | Not present; unit suite passes | Yes / Yes | No | No | Side project; not a core solve |
| — | Kaggle | TrackML Particle Tracking | Yes | N | N | N | Not present | Yes / Yes | No | No | Attempt only, not solved |
| — | Geometry | Minimum Enclosing Circle | Yes | Yes | Yes | Yes | Pass; randomized/differential | Yes / Yes | No | No | Side project; not a core solve |
| — | Physics | N-Body Symplectic Mini-Project | Yes | Yes | N | Yes | Not present; unit suite passes | Yes / Yes | No | No | Side project; not a core solve |
| — | Probability | Random-Walk Hitting Times | Yes | Yes | Yes | Yes | Pass; randomized/differential | No / Yes | No | No | Side project; not a core solve |
| — | Kaggle | Causal Uplift Simulation | Yes | N | N | N | Not present | No / Yes | No | No | Attempt only, not solved |
| — | Kaggle | Adversarial Validation | Yes | N | N | N | Not present | No / Yes | No | No | Attempt only, not solved |
| — | Control | PID Pendulum | Yes | Yes | N | Yes | Not present; unit suite passes | No / Yes | No | No | Side project; not a core solve |
| — | Crypto | Hash-Fingerprint Design | Yes | Yes | N | Yes | Not present; unit suite passes | No / Yes | No | No | Side project; not a core solve |
| — | AI | MLP from Scratch: XOR | Yes | Yes | Yes | Yes | Not present | No / Yes | No | No | Side project; not a core solve |
| — | AI | Reinforcement Learning Gridworld | Yes | Yes | Yes | Yes | Not present | No / No | No | No | Side project; not a core solve |
| — | AI | Tiny Transformer Copy Task | Yes | Yes | Yes | Yes | Not present | Yes / Yes | No | No | Side project; not a core solve |
| — | AI | Adversarial Neural Network | Yes | Yes | Yes | Yes | Pass; randomized/differential | Yes / Yes | No | No | Side project; not a core solve |
| — | AI | CNN from Scratch: Convolution and Pooling | Yes | Yes | N | Yes | Not present; unit suite passes | No / No | No | No | Side project; not a core solve |
| — | AI | RNN from Scratch: Sequence Modeling | Yes | Yes | N | Yes | Pass; randomized/differential | No / No | No | No | Side project; not a core solve |
| — | AI | Tiny GAN | Yes | Yes | N | Yes | Pass; randomized/differential | No / No | No | No | Side project; not a core solve |
| — | AI | Graph Neural Network Message Passing | Yes | Yes | N | Yes | Not present; unit suite passes | No / No | No | No | Side project; not a core solve |
| — | AI | Diffusion Denoising Toy | Yes | Yes | N | Yes | Pass; randomized/differential | No / No | No | No | Side project; not a core solve |
| — | AI | Bayesian Hyperparameter Optimization | Yes | Yes | N | Yes | Pass; randomized/differential | No / Yes | No | No | Side project; not a core solve |
| — | AI | Model Calibration and Fairness | Yes | Yes | N | Yes | Not present; unit suite passes | No / Yes | No | No | Side project; not a core solve |
| — | AI | Data Poisoning and Backdoor Detection | Yes | Yes | N | Yes | Not present; unit suite passes | No / No | No | No | Side project; not a core solve |
| — | AI | Sparse Feature Interpretability | Yes | Yes | N | Yes | Not present; unit suite passes | No / No | No | No | Side project; not a core solve |
| — | Kaggle | RSNA Pneumonia Detection | Yes | N | N | N | Not present | No / Yes | No | No | Attempt only, not solved |
| — | Kaggle | AI Mathematical Olympiad | Yes | N | N | N | Not present | No / Yes | No | No | Attempt only, not solved |
| — | Kaggle | Toxic Comment Classification | Yes | N | N | N | Not present | No / Yes | No | No | Attempt only, not solved |
| — | Kaggle | Deepfake Detection Challenge | Yes | N | N | N | Not present | No / Yes | No | No | Attempt only, not solved |
| — | AI | PyTorch Foundations: MLP/CNN/Transformer | Yes | N | N | N | Not present | No / Yes | No | No | Side project; not a core solve |
| — | Kaggle | Submission and Benchmark Harness | N | N | N | N | Not present | N / N | No | No | Infrastructure, not a problem solve |

## Dashboard rows that were overstated

Before the existing conservative dashboard change, every `Implemented`
tracker row was counted as solved. The old headline consequently overstated
progress. Platform totals affected included:

- AI: 14/14 was overstated
- AtCoder: 1/1 was overstated
- Codeforces: 2/2 was overstated
- Control: 1/1 was overstated
- Crypto: 1/1 was overstated
- CSES: 2/2 was overstated
- Geometry: 3/3 was overstated
- Kaggle: all implementation/harness rows were overstated; Kaggle itself had
  only one claimed solved row and should remain a side-project track
- Kattis: 2/2 was overstated
- LeetCode: 3/3 was overstated
- Physics: 4/4 was overstated
- Probability: 1/1 was overstated
- Project Euler: 1/1 was overstated

No tracked row has a sufficient independent re-solve record, so all solved
counts should remain zero until explicit `Re-solved` evidence is added.

## Project Euler rule check

No folder or public implementation for a problem above #100 is present.
