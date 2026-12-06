# Contributing

## Workflow

Use Pólya's four phases for every nontrivial problem:

1. Understand the unknown, constraints, edge cases, and small examples.
2. Plan a simpler case, brute force, and candidate algorithm.
3. Implement the brute force and optimized solution, then prove correctness.
4. Stress-test, document the key insight, and schedule spaced re-solving.

## Validation

```powershell
python -m ruff format .
python -m ruff check .
python -m compileall -q .
python -m pytest --cov=. --cov-report=term-missing -q
```

## Standard problem structure

Each problem folder should contain:

- `notes.md` — Pólya phases, invariant, proof, complexity, and re-solve dates.
- `brute.py` — an independent, usually simple reference implementation.
- `solution.py` — the target implementation and public solve function.
- `test_solution.py` — deterministic edge cases and randomized differential tests.

A solved entry also needs a passing brute-force differential test, a documented time/space complexity, and a tracker review date.

## Conventions

- Folder names use `<number>-<slug>` or `<topic>-<name>`.
- Put the independent reference implementation in `brute.py`.
- Put the target implementation in `solution.py`.
- Put randomized differential tests in a `test_solution.py` or `*_test.py` file.
- Keep tests independent of machine-specific absolute paths.
- Never mark a solution complete until the proof, complexity, and stress tests are documented.
