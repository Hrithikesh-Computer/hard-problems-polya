# Responsible AI Tradeoffs

- **Recognise it when:** correctness, calibration, group performance, privacy, robustness, and interpretability all matter.
- **Core idea:** define each metric and stakeholder first; reveal Pareto tradeoffs rather than claiming a universal fairness or safety score.
- **Template code:** baseline -> subgroup bins -> calibration/error metrics -> uncertainty intervals -> mitigation comparison.
- **Problems that used it:** model calibration/fairness, poisoning/backdoors, interpretability sparse features.
- **Common pitfalls:** proxy metrics mistaken for fairness, small subgroups, leakage, broad conclusions from one dataset, and hiding tradeoffs.
