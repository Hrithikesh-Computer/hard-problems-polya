import pytest

from test_support import load_module

rsna = load_module("rsna_baseline", "kaggle/rsna-pneumonia-detection/baseline.py")


def test_mean_dice_uses_sum_of_mask_sizes_and_handles_empty_masks() -> None:
    assert rsna.mean_dice([{1, 2}, {3}, set()], [{2, 3}, {3}, set()]) == pytest.approx((0.5 + 1 + 1) / 3)
    assert rsna.mean_dice([], []) == 0.0
    with pytest.raises(ValueError):
        rsna.mean_dice([{1}], [])


def test_patient_splits_keep_each_patient_in_one_fold() -> None:
    patients = ["a", "a", "b", "b", "c", "c", "d", "d"]
    labels = [0, 0, 1, 1, 0, 0, 1, 1]
    for train_indices, validation_indices in rsna.patient_group_splits(patients, labels, folds=2):
        train_patients = {patients[index] for index in train_indices}
        validation_patients = {patients[index] for index in validation_indices}
        assert train_patients.isdisjoint(validation_patients)
