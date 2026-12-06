# Toxic Comment Classification

- Platform / link: Kaggle Jigsaw Toxic Comment Classification
- Difficulty: Featured NLP competition

## Understand

- Unknown: Predict multiple toxic-language labels for comments.
- Given: text and multilabel targets.
- Metric: mean column-wise AUC.
- Edge cases: sarcasm, negation, obfuscated profanity, overlap labels, distribution shift.

## Plan

- Baseline: TF-IDF + linear model.
- Stronger: character n-grams, transformer fine-tuning, adversarial validation, OOD review.
- Key insight: character-level features often expose obfuscation while transformers capture context.
