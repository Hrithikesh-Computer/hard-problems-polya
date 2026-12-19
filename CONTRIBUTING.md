# Contributing

## Workflow

Use Pólya's four phases for every nontrivial problem:

1. Understand the unknown, constraints, edge cases, and small examples.
2. Plan a simpler case, brute force, and candidate algorithm.
3. Implement the brute force and optimized solution, then prove correctness.
4. Stress-test, document the key insight, and schedule spaced re-solving.

## Setup

Use Python 3.12–3.14, GNU Make, and uv. From the repository root, run
`make setup` to create `.venv` and install the hash-locked development
requirements. `make test` runs the test suite. The manual setup commands below
remain available if Make or uv is not installed.

### Bash (macOS / Linux)

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### PowerShell (Windows)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Algorithm-only work does not need AI or Kaggle libraries. Install
`.[ai,kaggle]` for the full repository suite, or `.[ai,vision]` for the
adversarial benchmark's MNIST/CIFAR-10 loaders.

### Installable tooling package

The `hard-problems-polya` distribution contains only repository tooling under
the `polya_tools` import namespace; individual study solutions are not part of
the package. After its first successful PyPI release, install it with
`python -m pip install hard-problems-polya`. It has not been published yet.
It provides `polya-dashboard`, `polya-new-problem`,
`polya-prepare-submission`, and `polya-validate-submission` commands.
The existing `python scripts/...` commands remain available from a checkout.

PyPI publishing is gated on a published GitHub Release in
`.github/workflows/publish.yml`. Before the first release, configure PyPI
Trusted Publishing for owner `Hrithikesh-Computer`, repository
`hard-problems-polya`, workflow `publish.yml`, and GitHub environment `pypi`.
No PyPI token or local upload is used.

## Validation

```bash
python scripts/check_repo.py
python -m compileall -q .
python -m ruff check .
python -m ruff format --check .
python scripts/generate_dashboard.py --check
python scripts/check_tracker_freshness.py
python scripts/check_tracker_freshness.py --strict
python scripts/check_euler_policy.py
python -m mypy
python -m pip check
python -m pytest --cov=. --cov-report=term-missing -q
```

The tracker freshness command is advisory by default: it reports overdue
reviews without making routine CI fail because of a personal study backlog.
Use `--strict` when deliberately enforcing the spaced-repetition schedule.
Do not move a review date forward or mark a problem re-solved until the
independent review has actually been completed and recorded in the tracker.
A malformed tracker date or unreadable tracker file remains an error.

Run `python -m ruff format .` to apply formatting before committing. The mypy
file set and options live in `[tool.mypy]` in `pyproject.toml`.

The CI benchmark command runs the PyTorch XOR experiment and reports measured
classification error (`mean`) and accuracy on the full XOR truth table (the
same four inputs used for training). This is a training/implementation smoke
metric, not a held-out generalization estimate. The output also records seed,
runtime, Python, and hardware metadata. The regression checker fails on missing
or invalid results and enforces the maximum error regression relative to the
recorded baseline plus the minimum accuracy in `benchmarks/benchmark-baseline.json`.

### Solved checklist

Before changing a tracker status to `Solved`:

- [ ] `notes.md` is complete through Phase 4 and records a one-sentence key insight.
- [ ] `brute.py` exists and a randomized stress test against it passes.
- [ ] The notes contain a correctness argument.
- [ ] The solution was independently re-solved without notes at least one week later.

Use `Re-solved` only after a later scheduled independent re-solve also passes.
Side projects should use track-appropriate validation and remain separate from
the algorithmic solved totals.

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

## Engineering principles and releases

Read [the engineering principles](docs/engineering-principles.md) before
changing problem-status rules or repository-wide checks. The four-week tooling
freeze in the README remains in effect.

Use semantic versions (`MAJOR.MINOR.PATCH`) and matching `vX.Y.Z` tags for
releases. Update [CHANGELOG.md](CHANGELOG.md) from verified changes, and tag
only a reviewed, clean commit. The current package metadata is not evidence of
a published release.

## Good first issues

Before a contribution, read `docs/PRINCIPLES.md`, `ROADMAP.md`, and
`CONTRIBUTING.md`. New contributors should look for an issue explicitly labeled
`good-first-issue`; these should require a small, bounded change with a
clear test or documentation check. Maintainers should include the evidence
command and affected file in the issue before applying the label.
