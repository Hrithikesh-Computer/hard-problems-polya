import csv
import json
import sys
from dataclasses import asdict

import pytest

from test_support import load_module

solution = load_module(
    "adversarial_solution_benchmark_dependency",
    "ai/adversarial-neural-network/solution.py",
)
sys.modules["solution"] = solution
benchmark = load_module(
    "adversarial_benchmark",
    "ai/adversarial-neural-network/benchmark.py",
)


def _require_torch():
    try:
        import torch
    except ImportError as exc:
        pytest.skip(f"PyTorch unavailable in this environment: {exc}")
    return torch


def test_synthetic_adversarial_benchmark_is_reproducible() -> None:
    first = benchmark.benchmark(seed=20261210, epsilon=0.1)
    second = benchmark.benchmark(seed=20261210, epsilon=0.1)

    assert first == second
    assert first["sample_count"] == 500
    assert 0.0 <= first["clean_accuracy"] <= 1.0
    assert 0.0 <= first["fgsm_accuracy"] <= 1.0
    assert 0.0 <= first["pgd_accuracy"] <= 1.0
    assert 0.0 <= first["fgsm_success"] <= 1.0
    assert 0.0 <= first["pgd_success"] <= 1.0


def test_torch_benchmark_runs_training_and_saves_checkpoints(tmp_path) -> None:
    _require_torch()
    torch_benchmark = load_module(
        "adversarial_torch_benchmark",
        "ai/adversarial-neural-network/torch_benchmark.py",
    )
    result = torch_benchmark.run_benchmark(
        seed=20261210,
        epsilon=8 / 255,
        epochs=1,
        pgd_steps=1,
        epsilons=[8 / 255],
        checkpoint_dir=tmp_path,
        evaluation_pgd_steps=2,
        evaluation_pgd_restarts=2,
        spsa_steps=1,
        spsa_directions=2,
    )

    assert result.train_samples == 1200
    assert result.test_samples == 300
    assert result.dataset == "synthetic"
    assert result.epochs == 1
    assert "SPSA" in result.threat_model
    assert 0.0 <= result.baseline_clean_accuracy <= 1.0
    assert 0.0 <= result.baseline_attack_accuracy <= 1.0
    assert 0.0 <= result.robust_clean_accuracy <= 1.0
    assert 0.0 <= result.robust_attack_accuracy <= 1.0
    assert 0.0 <= result.baseline_spsa_accuracy <= 1.0
    assert 0.0 <= result.robust_spsa_accuracy <= 1.0
    assert result.train_pgd_steps == 1
    assert result.evaluation_pgd_steps == 2
    assert result.evaluation_pgd_restarts == 2
    assert result.spsa_steps == 1
    assert result.spsa_directions == 2
    assert (tmp_path / "baseline-seed-20261210.pt").is_file()
    assert (tmp_path / "robust-seed-20261210.pt").is_file()
    assert set(result.epsilon_sweep["baseline"]) == {f"{8 / 255:.6f}"}

    record = asdict(result)
    aggregate = torch_benchmark.aggregate_results([record])
    assert aggregate["baseline_clean_accuracy"]["mean"] == result.baseline_clean_accuracy
    json_path = tmp_path / "nested" / "benchmark.json"
    payload = {"runs": [record], "aggregate": aggregate}
    torch_benchmark.write_json(json_path, payload)
    assert json.loads(json_path.read_text(encoding="utf-8")) == payload
    csv_path = tmp_path / "benchmark.csv"
    torch_benchmark.write_csv(csv_path, [record])
    with csv_path.open(encoding="utf-8", newline="") as stream:
        row = next(csv.DictReader(stream))
    assert json.loads(row["epsilon_sweep"]) == result.epsilon_sweep


def test_torch_attack_helpers_keep_finite_feasible_bounds() -> None:
    torch = _require_torch()

    torch_benchmark = load_module(
        "adversarial_torch_helpers",
        "ai/adversarial-neural-network/torch_benchmark.py",
    )
    model = torch_benchmark.TinyClassifier(channels=1, classes=2)
    images = torch.full((4, 1, 8, 8), 0.5)
    labels = torch.tensor([0, 1, 0, 1])

    fgsm = torch_benchmark.fgsm_attack(model, images, labels, 8 / 255)
    pgd = torch_benchmark.pgd_attack(
        model,
        images,
        labels,
        epsilon=8 / 255,
        alpha=0.01,
        steps=2,
        restarts=3,
    )
    targeted = torch_benchmark.pgd_attack(
        model,
        images,
        (labels + 1) % 2,
        epsilon=8 / 255,
        alpha=0.01,
        steps=2,
        targeted=True,
    )
    torch_benchmark.seed_everything(11)
    spsa = torch_benchmark.spsa_attack(
        model,
        images,
        labels,
        epsilon=8 / 255,
        alpha=0.01,
        steps=2,
        directions=2,
    )

    for attacked in (fgsm, pgd, targeted, spsa):
        assert torch.isfinite(attacked).all()
        assert ((attacked >= 0.0) & (attacked <= 1.0)).all()
        assert ((attacked - images).abs() <= 8 / 255 + 1e-6).all()

    with pytest.raises(ValueError):
        torch_benchmark.spsa_attack(model, images, labels, 0.1, 0.01, steps=0)


def test_torch_metrics_and_aggregation() -> None:
    torch = _require_torch()

    torch_benchmark = load_module(
        "adversarial_torch_metrics",
        "ai/adversarial-neural-network/torch_benchmark.py",
    )
    labels = torch.tensor([0, 1, 0, 1])
    logits = torch.tensor(
        [
            [0.9, 0.1],
            [0.2, 0.8],
            [0.6, 0.4],
            [0.3, 0.7],
        ]
    )

    ece = torch_benchmark.expected_calibration_error(labels, logits)
    assert 0.0 <= ece <= 1.0
    assert 0.0 <= torch_benchmark.top_k_accuracy(logits, labels, 1) <= 1.0

    assert torch_benchmark.aggregate_results([]) == {}


def test_targeted_success_uses_initially_correct_denominator() -> None:
    torch = _require_torch()

    torch_benchmark = load_module(
        "adversarial_torch_targeted_metrics",
        "ai/adversarial-neural-network/torch_benchmark.py",
    )
    labels = torch.tensor([0, 1, 1, 0])
    clean = torch.tensor([0, 0, 1, 0])
    targeted = torch.tensor([1, 1, 0, 0])
    targets = torch.tensor([1, 0, 0, 1])

    assert torch_benchmark.targeted_success(clean, targeted, labels, targets) == 2 / 3
    assert (
        torch_benchmark.targeted_success(
            torch.tensor([1, 0]),
            torch.tensor([0, 1]),
            torch.tensor([0, 1]),
            torch.tensor([1, 0]),
        )
        == 0.0
    )


def test_transfer_diagnostic_compares_attacks_on_same_target_model() -> None:
    torch = _require_torch()
    from torch.utils.data import DataLoader, TensorDataset

    torch_benchmark = load_module(
        "adversarial_torch_transfer_check",
        "ai/adversarial-neural-network/torch_benchmark.py",
    )
    model = torch_benchmark.TinyClassifier(channels=1, classes=2)
    images = torch.full((4, 1, 8, 8), 0.5)
    labels = torch.tensor([0, 1, 0, 1])
    loader = DataLoader(TensorDataset(images, labels), batch_size=2)

    result = torch_benchmark.transfer_check(model, model, loader, epsilon=0.1, pgd_steps=2)

    assert result["target_whitebox_attack_accuracy"] == result["target_transfer_attack_accuracy"]
    assert result["gradient_masking_gap"] == 0.0


def test_limit_dataset_is_seeded_and_validates_sample_count() -> None:
    torch = _require_torch()
    from torch.utils.data import TensorDataset

    torch_benchmark = load_module(
        "adversarial_torch_dataset_limits",
        "ai/adversarial-neural-network/torch_benchmark.py",
    )
    dataset = TensorDataset(torch.arange(20).reshape(10, 2), torch.arange(10))

    first = torch_benchmark.limit_dataset(dataset, 4, seed=7)
    second = torch_benchmark.limit_dataset(dataset, 4, seed=7)
    assert len(first) == len(second) == 4
    assert [first[index][1].item() for index in range(4)] == [second[index][1].item() for index in range(4)]
    with pytest.raises(ValueError):
        torch_benchmark.limit_dataset(dataset, 0, seed=7)


def test_real_digits_dataset_split_is_seeded_and_stratified() -> None:
    torch = _require_torch()

    torch_benchmark = load_module(
        "adversarial_torch_real_digits",
        "ai/adversarial-neural-network/torch_benchmark.py",
    )
    train, test = torch_benchmark.sklearn_digits_dataset(seed=23)
    train_again, test_again = torch_benchmark.sklearn_digits_dataset(seed=23)

    assert len(train) + len(test) == 1797
    assert set(train.tensors[1].tolist()) == set(range(10))
    assert set(test.tensors[1].tolist()) == set(range(10))
    assert train.tensors[0].shape[1:] == (1, 8, 8)
    assert train.tensors[0].min() >= 0.0
    assert train.tensors[0].max() <= 1.0
    assert torch.equal(train.tensors[0], train_again.tensors[0])
    assert torch.equal(test.tensors[0], test_again.tensors[0])
    all_labels = torch.cat((train.tensors[1], test.tensors[1]))
    for label in range(10):
        total = int((all_labels == label).sum())
        assert int((test.tensors[1] == label).sum()) == round(total * 0.2)
