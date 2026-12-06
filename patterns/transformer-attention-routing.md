# Transformer Attention Routing

- **Recognise it when:** a sequence task requires copying, matching, sorting, retrieval, or variable-position dependencies.
- **Core idea:** learned queries retrieve learned key/value representations through scaled dot-product attention; positional information determines ordering.
- **Template code:** embedding + positional encoding -> scaled dot-product attention -> residual/feed-forward block -> next-token output.
- **Problems that used it:**
  - Tiny Transformer copy task.
- **Common pitfalls:** leakage through future tokens, forgetting scaling in dot products, no positional information, misleading held-out length, and interpreting aggregate attention as guaranteed causality.
