# Contributing

## Workflow

Use Pólya's four phases for every nontrivial problem:

1. Understand the unknown, constraints, edge cases, and small examples.
2. Plan a simpler case, brute force, and candidate algorithm.
3. Implement the brute force and optimized solution, then prove correctness.
4. Stress-test, document the key insight, and schedule spaced re-solving.

## Validation

```powershell
python scripts/check_repo.py
python -m compileall -q .
python -m ruff check .
python -m ruff format --check .
python scripts/generate_dashboard.py --check
python -m mypy test_support.py test_rerooting.py codeforces/1439c-greedy-shopping/solution.py
python -m pytest --cov=. --cov-report=term-missing -q
```

Run `python -m ruff format .` to apply formatting before committing. The full test suite imports optional AI and Kaggle dependencies; install them
with `python -m pip install -e ".[ai,kaggle]"` when running all tests. Install
`.[ai,vision]` to use the adversarial benchmark's MNIST/CIFAR-10 loaders.

The CI benchmark command runs the PyTorch XOR experiment and reports measured
classification error (`mean`) and accuracy on the full XOR truth table (the
same four inputs used for training). This is a training/implementation smoke
metric, not a held-out generalization estimate. The output also records seed,
runtime, Python, and hardware metadata. The regression checker fails on missing
or invalid results and enforces the maximum error regression relative to the
recorded baseline plus the minimum accuracy in `benchmarks/benchmark-baseline.json`.

### Completion checklist

Before marking a problem implemented:

- [ ] Inputs, unknown, constraints, and a worked example are documented.
- [ ] A small independent brute-force oracle exists when the problem is algorithmic.
- [ ] Edge cases and invalid inputs have focused tests.
- [ ] Randomized stress tests are seeded and reproducible.
- [ ] The implementation includes a short correctness argument.
- [ ] Time and space complexity match the implementation.
- [ ] The notes state empirical versus proven results.
- [ ] ML, physics, Kaggle, and numerical claims identify held-out data, seeds, hardware, and limits.
- [ ] A spaced re-solve date is present in `tracker.md`.

## Problem metadata and structure

Create new notes with `python scripts/new_problem.py <platform> <id> <slug>`. The YAML front matter records `platform`, `source`, `difficulty`, `tags`, `constraints`, `hint_level`, and `review_date`. Keep those fields factual; use an empty string or empty tag list when a value has not been verified.

Every `notes.md` must include an `Introduction`, a `Use-Case Story`, and a `Problem Statement`. The introduction gives a plain-language overview without revealing the solution. The story grounds the task in a concrete, faithful situation and explains how the result would be used. The statement identifies the inputs, required result, and source constraints or evaluation criteria; verify missing details against the linked source instead of guessing.

For a completed algorithm problem, keep these files together:

- `notes.md` — Pólya phases, invariant, proof, complexity, and re-solve dates.
- `brute.py` — an independent, usually simple reference implementation.
- `solution.py` — the target implementation and public solve function.
- `test_solution.py` — deterministic edge cases and randomized differential tests.

A solved entry needs a passing brute-force differential test, documented time/space complexity, and a tracker review date. ML, Kaggle, physics, and geometry projects can use track-specific validation (for example, held-out metrics, analytic checks, conservation tests, or exact predicates) instead of forcing an irrelevant `brute.py` into the folder.

## Conventions

- Folder names use `<number>-<slug>` or `<topic>-<name>`.
- Put the independent reference implementation in `brute.py`.
- Put the target implementation in `solution.py`.
- Put randomized differential tests in a `test_solution.py` or `*_test.py` file.
- Keep tests independent of machine-specific absolute paths.
- Never mark a solution complete until the proof, complexity, and stress tests are documented.
- Keep `tracker.md` as the single source of status; regenerate the README dashboard with `python scripts/generate_dashboard.py` instead of maintaining counts separately.
