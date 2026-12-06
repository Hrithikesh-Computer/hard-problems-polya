# Adversarial Robustness

- **Recognise it when:** model accuracy must remain high under bounded input perturbations or reliability is required under distribution shift.
- **Core idea:** model the threat set, maximize loss within that set, and evaluate against an independent stronger attack.
- **Template code:** clean forward pass -> first-order loss gradient -> projected bounded perturbation -> retrain or attack.
- **Problems that used it:**
  - Adversarial neural-network robustness.
- **Common pitfalls:** evaluating only on training examples, hiding perturbation calculation in the test set, weaker-attack false confidence, and no clean-accuracy baseline.
