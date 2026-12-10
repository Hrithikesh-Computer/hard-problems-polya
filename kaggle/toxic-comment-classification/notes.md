# Toxic Comment Classification

- Platform / link: Kaggle Jigsaw Toxic Comment Classification
- Difficulty: Featured NLP competition

## Introduction

The task is: Predict multiple toxic-language labels for comments.

## Use-Case Story

A moderation queue receives a large volume of comments and needs to flag several kinds of harmful language. Because one comment can have multiple labels, the system must not force every example into a single category.

## Problem Statement

- **Inputs / data:** text and multilabel targets.
- **Required result / objective:** Predict multiple toxic-language labels for comments.
- **Constraints / evaluation criteria:** Competition data, label schema, split, submission format, and metric are not bundled; inspect the official competition statement before any real submission.

## Understand

- Unknown: Predict multiple toxic-language labels for comments.
- Given: text and multilabel targets.
- Metric: mean column-wise AUC.
- Edge cases: sarcasm, negation, obfuscated profanity, overlap labels, distribution shift.

## Plan

- Baseline: TF-IDF + linear model.
- Stronger: character n-grams, transformer fine-tuning, adversarial validation, OOD review.
- Key insight: character-level features often expose obfuscation while transformers capture context.

## Runnable educational baseline and data limits

`baseline.py` provides `train_tfidf_baseline(texts, labels)` for fitting a word unigram/bigram TF-IDF and one-vs-rest logistic classifier, along with a mean column-wise AUC helper. Labels must be a binary two-dimensional matrix; call the fitted pipeline's `predict_proba` for per-label scores. This is a local educational model only: no competition CSVs, official split, exact submission formatter, or leaderboard evaluation is included. No leaderboard score is claimed.

Run its synthetic tests from the repository root with `pytest kaggle/toxic-comment-classification/test_baseline.py`.
