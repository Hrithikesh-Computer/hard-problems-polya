# RSNA Pneumonia Detection

- Platform / link: Kaggle RSNA Pneumonia Detection Challenge
- Difficulty: Research/AI competition

## Understand

- Unknown: Detect lung-opacities and output localization boxes in chest radiographs.
- Given: DICOM images and annotations.
- Metric: mean average precision over acceptable localization/overlap.
- Edge cases: missing laterality, duplicate studies, low-quality scans, class imbalance.

## Plan

- Baseline: binary classification by subject before boxes.
- Validation: patient-level/subject-level splits.
- Key insight: leakage-free subject separation and class imbalance are more important initially than exotic architectures.
