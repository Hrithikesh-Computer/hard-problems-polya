# AI Mathematical Olympiad

- Platform / link: Kaggle / AI Mathematical Olympiad
- Difficulty: Research/AI competition

## Introduction

The task is: Generate correct mathematical proofs or final answers under strict response verification.

## Use-Case Story

A competition system receives a mathematical problem and must return an answer that an exact verifier can check. The solver must pair reasoning or candidate generation with reliable answer extraction and validation.

## Problem Statement

- **Inputs / data:** Olympiad-style problems and grader rules.
- **Required result / objective:** Generate correct mathematical proofs or final answers under strict response verification.
- **Constraints / evaluation criteria:** distinguish plausible generated text from formally or numerically verified answers.

## Visualized

For the toy equation `2x + 3 = 11`, a candidate answer `x = 4` can be checked
by substitution: `2(4) + 3 = 11`, so it satisfies the equation. A fluent
explanation without a valid substitution or proof would not pass this check;
the example illustrates answer verification, not the competition's full
problem-solving task.

## Understand

- Unknown: Generate correct mathematical proofs or final answers under strict response verification.
- Given: Olympiad-style problems and grader rules.
- Conditions: distinguish plausible generated text from formally or numerically verified answers.
- Edge cases: hallucinated intermediate facts, invalid proof steps, sign errors, domain restrictions.

## Plan

- Baseline: sampling, answer extraction, and independent verification.
- Stronger: external-tool planning, verifier-guided beam search, majority voting, and proof checking.
- Key insight: final answer selection is a ranking problem only if an independent verifier exists.

## Runnable educational baseline and data limits

`baseline.py` contains an offline candidate-voting helper, confidence calculation, and a verifier callback that accepts the first candidate the caller can independently check. It does not generate solutions, prove them, or access an inference model; majority agreement is not evidence of mathematical correctness. Competition prompts, grader/verifier access, and model credentials are not supplied, so this is not a runnable solver or valid leaderboard submission. No accuracy or leaderboard score is claimed.

Run the helper tests from the repository root with `pytest kaggle/kaggle-ai-math-olympiad/test_baseline.py`.
