# Copilot Instructions

## Repository purpose

This is a Pólya-style algorithm and computation practice repository. Its primary
track is difficult competitive-programming and algorithm problems; AI, Kaggle,
geometry, physics, control, crypto, probability, and experiment work are auxiliary
labs that must remain separate from core algorithm status.

The repository is an evidence loop, not a reusable algorithm service or a mastery
score. It contains problem notes, independent references, candidate solutions,
tests, proofs, tracker records, and generated documentation.

## Engineering principles

- Start from the problem contract: unknown, inputs, constraints, output, edge
  cases, units, and evaluation criteria.
- Follow Pólya's phases: understand, plan with a simpler/reference case, carry out,
  then look back and document alternatives and limitations.
- State invariants and correctness arguments; distinguish proof from tests.
- Prefer depth and reproducibility over adding many shallow entries.
- Preserve separation between core algorithm evidence and auxiliary experiments.
- Keep changes small and compatible with the existing evidence and tooling.
- Read `CONTRIBUTING.md`, `docs/engineering-principles.md`, `docs/PRINCIPLES.md`,
  and the relevant ADRs before changing repository-wide conventions or status rules.

## Architecture constraints

- Core problem folders use platform/topic naming such as
  `<number>-<slug>` or `<topic>-<name>`.
- A normal completed core problem keeps `notes.md`, `brute.py`, `solution.py`,
  and `test_solution.py` together. Track-specific labs may use a different
  reference or validation (for example analytic, conservation, held-out, or
  numerical checks).
- `solution.py` is the candidate implementation and should expose a public
  `solve` function when the problem pattern supports it. `brute.py` is an
  independent simple reference, not a copy of the candidate.
- `tracker.md` is the single source of status. Regenerate the README/dashboard
  with `python scripts/generate_dashboard.py`; do not hand-maintain counts.
- `polya_tools/` contains installable repository tooling only. The distribution
  does not include individual study solutions.
- Keep external statements and platform ratings untrusted until verified. Do not
  infer or claim external judge acceptance, release status, or measured mastery.
- Do not add infrastructure or tooling during the documented four-week tooling
  freeze unless the task explicitly requires a repository check or independent
  evidence improvement.

## Coding conventions

- Use Python 3.12-3.14 syntax and behavior; target Python 3.12 in Ruff and mypy.
- Use Ruff formatting and the 120-column line limit. Ruff lint rules are `E`,
  `F`, and `I`.
- Keep imports, public functions, and helpers explicit; avoid repository-wide
  absolute paths and machine-specific assumptions.
- Use `test_support.load_module()` for portable loading of problem modules.
- Tests should use deterministic edge cases and fixed-seed randomized
  differential checks where a simple reference is practical.
- Use exact predicates (for example cross products) for integer geometry. For
  floating-point geometry, physics, or numerical code, state the tolerance,
  units, degeneracies, and an appropriate convergence or analytic check.
- Keep benchmark claims tied to measured, bounded inputs and recorded metadata.

## Testing expectations

- Use `make setup` for the hash-locked development environment.
- Run the smallest relevant pytest file first, then repository checks for shared
  tooling or documentation changes.
- Common commands:
  - `make test`
  - `make lint`
  - `make format` or `python -m ruff format --check .`
  - `python scripts/check_repo.py`
  - `python scripts/generate_dashboard.py --check`
  - `python scripts/check_tracker_freshness.py`
- Before changing solved status or tracker evidence, verify the complete solved
  checklist: complete `notes.md`, passing reference differential stress test,
  written correctness argument, and independent re-solve at least one week later.
- CI also covers Python 3.12-3.14, mypy, coverage at 80% in the workflow,
  public-doc checks, package smoke tests, Kaggle tests, and platform-specific
  benchmark/regression checks.

## Documentation standards

- Use [TEMPLATE.md](TEMPLATE.md) for new problem notes. Every note must include
  Introduction, Use-Case Story, and Problem Statement sections.
- Record Pólya phases, the key insight, invariant/proof, complexity, stress-test
  result, limitations, and re-solve dates.
- Update `tracker.md` and regenerate the dashboard after evidence changes.
- Update `CHANGELOG.md` for verified user-visible or release changes. Use semantic
  versions and matching `vX.Y.Z` tags for releases; package metadata is not
  evidence of a release.
- Keep claims descriptive and explicitly mark local, bounded, or pending evidence.
  Do not rewrite the evidence ledger unless the change is measured and the
  appropriate update command or source supports it.

## Evidence and verification

- Every change should include relevant commands and outcomes in the final summary
  or PR verification section.
- Pass tests and proof together: passing tests are evidence, not correctness.
- For tracker/status changes, cite the note, test, reference, proof, and review
  date. Do not mark `Solved` or `Re-solved` from code alone.
- Use source links for problem metadata and verify copied constraints, ratings,
  and evaluation criteria instead of guessing.
- Keep random seeds, tolerances, hardware/runtime metadata, and limitations where
  applicable. Do not turn benchmark output into external-judge or generalization
  claims.

## Explicitly prohibited behaviors

- Do not claim a problem is solved or re-solved without all required evidence.
- Do not combine auxiliary track work into core solved totals or inflate dashboard
  counts.
- Do not copy the candidate's assumptions into `brute.py`, or use a reference that
  is not independently meaningful.
- Do not hand-maintain generated README/dashboard counts or edit tracker evidence
  without a corresponding test, proof, or documented re-solve.
- Do not add guessed constraints, copied statements, private problem data,
  credentials, or machine-specific absolute paths.
- Do not present local test results, benchmark reports, or package metadata as
  external judge acceptance, production readiness, release publication, or
  measured skill improvement.
- Do not create separate path-specific instruction files unless repository-wide
  guidance is insufficient for a genuinely distinct subsystem.
