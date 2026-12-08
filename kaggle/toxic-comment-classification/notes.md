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
- **Constraints / evaluation criteria:** Exact limits, assumptions, and evaluation criteria are not recorded in this note; verify them against the linked source before implementation.

## Understand

- Unknown: Predict multiple toxic-language labels for comments.
- Given: text and multilabel targets.
- Metric: mean column-wise AUC.
- Edge cases: sarcasm, negation, obfuscated profanity, overlap labels, distribution shift.

## Plan

- Baseline: TF-IDF + linear model.
- Stronger: character n-grams, transformer fine-tuning, adversarial validation, OOD review.
- Key insight: character-level features often expose obfuscation while transformers capture context.
