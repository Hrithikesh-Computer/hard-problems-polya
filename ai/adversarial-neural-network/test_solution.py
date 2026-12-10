import random

import pytest

from test_support import load_module

module = load_module("adversarial_solution", "ai/adversarial-neural-network/solution.py")
brute = load_module("adversarial_brute", "ai/adversarial-neural-network/brute.py")


def test_fgsm_bounds_and_direction() -> None:
    image = [0.5, 0.5]
    attacked = module.fgsm(image, [1.0, -1.0], 0.1)

    assert all(0.0 <= pixel <= 1.0 for pixel in attacked)
    assert attacked == [0.6, 0.4]


def test_fgsm_clips_to_image_bounds_and_preserves_zero_gradient() -> None:
    assert module.fgsm([0.02, 0.98, 0.5], [-1.0, 1.0, 0.0], 0.1) == [0.0, 1.0, 0.5]


def test_pgd_stays_in_linf_and_pixel_box() -> None:
    image = [0.95, 0.05]
    attacked = module.pgd(image, lambda point: [1.0, -1.0], epsilon=0.1, alpha=0.03, steps=10)

    assert attacked == [1.0, 0.0]
    for original, pixel in zip(image, attacked):
        assert abs(pixel - original) <= 0.1 + 1e-12
        assert 0.0 <= pixel <= 1.0


def test_pgd_zero_steps_returns_clean_copy() -> None:
    image = [0.2, 0.7]
    result = module.pgd(image, lambda point: [1.0, 1.0], 0.1, 0.05, 0)

    assert result == image
    assert result is not image


def test_pgd_rejects_invalid_arguments() -> None:
    with pytest.raises(ValueError):
        module.pgd([0.5], lambda point: [1.0], epsilon=-0.1, alpha=0.1, steps=1)
    with pytest.raises(ValueError):
        module.pgd([0.5], lambda point: [1.0], epsilon=0.1, alpha=-0.1, steps=1)
    with pytest.raises(ValueError):
        module.pgd([0.5], lambda point: [1.0], epsilon=0.1, alpha=0.1, steps=-1)


def test_fgsm_rejects_mismatched_and_invalid_values() -> None:
    with pytest.raises(ValueError):
        module.fgsm([0.5], [1.0, -1.0], 0.1)
    with pytest.raises(ValueError):
        module.fgsm([], [], 0.1)
    with pytest.raises(ValueError):
        module.fgsm([float("nan")], [1.0], 0.1)


def test_brute_force_finds_first_failed_candidate() -> None:
    result, is_correct = brute.box_brute_force([0.5, 0.5], 0.1, lambda candidate: candidate[0] <= 0.5)

    assert is_correct is False
    assert result == [0.6, 0.4]


def test_brute_force_reports_all_candidates_safe() -> None:
    result, is_correct = brute.box_brute_force([0.5], 0.1, lambda candidate: True)

    assert is_correct is True
    assert result == [0.5]


def test_pgd_tracks_highest_loss_iterate() -> None:
    image = [0.5]
    loss_values = iter([1.0, 0.5, 2.0])

    def loss(point: list[float]) -> float:
        del point
        return next(loss_values)

    result = module.pgd(image, lambda point: [1.0], 0.1, 0.05, 2, loss=loss)

    assert result == [0.6]


def test_logistic_worst_case_is_eps_times_l1_norm() -> None:
    assert module.logistic_worst_case_logit_change([1.0, -2.0, 0.5], 0.1) == 0.35000000000000003


def test_attack_success_uses_initially_correct_denominator() -> None:
    rate = module.attack_success_rate(
        labels=[0, 1, 1, 1],
        clean_predictions=[0, 1, 0, 1],
        attacked_predictions=[1, 0, 0, 1],
    )

    assert rate == 2.0 / 3.0


def test_pgd_rejects_out_of_range_clean_image() -> None:
    with pytest.raises(ValueError):
        module.pgd([1.1], lambda point: [1.0], 0.1, 0.05, 1)


def test_project_pgd_step_uses_clipped_feasible_box() -> None:
    assert module.project_pgd_step([1.05, -0.2], [0.95, 0.05], 0.1) == [1.0, 0.0]


def test_pgd_default_alpha_is_two_point_five_epsilon_over_steps() -> None:
    result = module.pgd([0.5], lambda point: [1.0], epsilon=0.1, steps=10)

    assert result == [0.6]


def test_expected_calibration_error() -> None:
    ece = module.expected_calibration_error([1, 0, 1, 0], [0.9, 0.8, 0.7, 0.1])

    assert abs(ece - 0.325) < 1e-12


def test_logistic_worst_case_preserves_zero_gradient_and_reports_clipped_norm() -> None:
    norm, attacked = module.logistic_regression_worst_case([0.98, 0.5, 0.02], [1.0, 0.0, -1.0], 0.1)

    assert attacked == [1.0, 0.5, 0.0]
    assert norm == pytest.approx(0.02)


def test_pgd_random_restarts_choose_highest_loss_result() -> None:
    def loss(point: list[float]) -> float:
        return point[0]

    class FixedRng:
        def uniform(self, low: float, high: float) -> float:
            return low + 0.5 * (high - low)

    result = module.pgd_random_restarts(
        [0.5],
        lambda point: [1.0],
        epsilon=0.1,
        alpha=0.1,
        steps=1,
        loss=loss,
        restarts=3,
        rng=FixedRng(),
    )

    assert result == [0.6]


def test_brute_force_defaults_include_negative_offsets() -> None:
    result, is_correct = brute.box_brute_force(
        [0.5],
        0.1,
        lambda candidate: candidate[0] >= 0.5,
    )

    assert is_correct is False
    assert result == [0.4]


def test_expected_calibration_error_rejects_non_binary_labels() -> None:
    with pytest.raises(ValueError):
        module.expected_calibration_error([2], [0.5])


def test_pgd_rejects_boolean_radius() -> None:
    with pytest.raises(TypeError):
        module.pgd([0.5], lambda point: [1.0], epsilon=True, alpha=0.1, steps=1)


def test_attack_success_rejects_invalid_labels_and_predictions() -> None:
    with pytest.raises(ValueError):
        module.attack_success_rate([2], [0], [0])
    with pytest.raises(ValueError):
        module.attack_success_rate([1], [True], [1])


def test_brute_force_rejects_empty_offsets_and_out_of_range_images() -> None:
    with pytest.raises(ValueError):
        brute.box_brute_force([0.5], 0.1, lambda candidate: True, ())
    with pytest.raises(ValueError):
        brute.box_brute_force([1.1], 0.1, lambda candidate: True)


def test_reproducible_randomized_feasibility_stress() -> None:
    rng = random.Random(20261210)

    for _ in range(500):
        size = rng.randint(1, 8)
        image = [rng.random() for _ in range(size)]
        gradient = [rng.choice([-1.0, 0.0, 1.0]) * rng.random() for _ in range(size)]
        epsilon = rng.random()

        attacked = module.fgsm(image, gradient, epsilon)
        pgd_attacked = module.pgd(
            image,
            lambda point: gradient,
            epsilon=epsilon,
            alpha=rng.random() * epsilon,
            steps=rng.randint(0, 20),
        )

        for original, pixel in zip(image, attacked):
            assert abs(pixel - original) <= epsilon + 1e-12
            assert 0.0 <= pixel <= 1.0
        for original, pixel in zip(image, pgd_attacked):
            assert abs(pixel - original) <= epsilon + 1e-12
            assert 0.0 <= pixel <= 1.0


def test_pgd_random_start_is_sampled_from_feasible_interval() -> None:
    class RecordingRng:
        def __init__(self) -> None:
            self.bounds: list[tuple[float, float]] = []

        def uniform(self, low: float, high: float) -> float:
            self.bounds.append((low, high))
            return (low + high) / 2.0

    rng = RecordingRng()
    module.pgd(
        [0.02, 0.98],
        lambda point: [1.0, -1.0],
        epsilon=0.1,
        alpha=0.05,
        steps=0,
        random_start=True,
        rng=rng,
    )

    assert rng.bounds[0] == (pytest.approx(0.0), pytest.approx(0.12))
    assert rng.bounds[1] == (pytest.approx(0.88), pytest.approx(1.0))
