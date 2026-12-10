import argparse
import csv
import json
import math
import random
import statistics
from collections.abc import Sized
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, cast

import torch
from torch import nn
from torch.utils.data import DataLoader, Dataset, Subset, TensorDataset


@dataclass
class BenchmarkResult:
    seed: int
    epsilon: float
    dataset: str
    dataset_split: str
    epochs: int
    train_samples: int
    test_samples: int
    baseline_clean_accuracy: float
    baseline_attack_accuracy: float
    robust_clean_accuracy: float
    robust_attack_accuracy: float
    baseline_attack_success: float
    robust_attack_success: float
    baseline_fgsm_accuracy: float
    robust_fgsm_accuracy: float
    baseline_pgd_restarts_accuracy: float
    robust_pgd_restarts_accuracy: float
    baseline_targeted_success: float
    robust_targeted_success: float
    baseline_spsa_accuracy: float
    robust_spsa_accuracy: float
    baseline_clean_ece: float
    baseline_attack_ece: float
    robust_clean_ece: float
    robust_attack_ece: float
    train_pgd_steps: int
    evaluation_pgd_steps: int
    evaluation_pgd_restarts: int
    spsa_steps: int
    spsa_directions: int
    epsilon_sweep: dict[str, dict[str, dict[str, float]]]
    gradient_masking_check: dict[str, float]
    threat_model: str


def dataset_size(dataset: Dataset) -> int:
    return len(cast(Sized, dataset))


def seed_everything(seed: int) -> None:
    random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False


def synthetic_dataset(
    seed: int = 20261210,
    train_size: int = 1200,
    test_size: int = 300,
    nonlinear: bool = False,
):
    generator = torch.Generator().manual_seed(seed)
    train_images = torch.rand((train_size, 1, 8, 8), generator=generator)
    test_images = torch.rand((test_size, 1, 8, 8), generator=generator)

    def labels(images: torch.Tensor) -> torch.Tensor:
        if nonlinear:
            x = images[:, 0, :, 3].mean(dim=1) - 0.5
            y = images[:, 0, 3, :].mean(dim=1) - 0.5
            return ((x * y) < 0).long()
        left = images[:, 0, :, :4].mean(dim=(1, 2))
        right = images[:, 0, :, 4:].mean(dim=(1, 2))
        return (left > right).long()

    return TensorDataset(train_images, labels(train_images)), TensorDataset(test_images, labels(test_images))


def sklearn_digits_dataset(seed: int) -> tuple[TensorDataset, TensorDataset]:
    try:
        from sklearn.datasets import load_digits
    except ImportError as exc:
        raise RuntimeError("The real-image digits dataset requires scikit-learn") from exc

    digits = load_digits()
    images = torch.as_tensor(digits.images, dtype=torch.float32).unsqueeze(1) / 16
    labels = torch.as_tensor(digits.target, dtype=torch.long)
    generator = torch.Generator().manual_seed(seed)
    train_indices = []
    test_indices = []
    for label in range(10):
        indices = torch.where(labels == label)[0]
        indices = indices[torch.randperm(len(indices), generator=generator)]
        test_count = max(1, round(len(indices) * 0.2))
        test_indices.extend(indices[:test_count].tolist())
        train_indices.extend(indices[test_count:].tolist())

    train_order = torch.randperm(len(train_indices), generator=generator)
    test_order = torch.randperm(len(test_indices), generator=generator)
    train_indices_tensor = torch.tensor(train_indices)[train_order]
    test_indices_tensor = torch.tensor(test_indices)[test_order]
    return (
        TensorDataset(images[train_indices_tensor], labels[train_indices_tensor]),
        TensorDataset(images[test_indices_tensor], labels[test_indices_tensor]),
    )


def torchvision_dataset(name: str, data_dir: Path):
    try:
        import torchvision
        import torchvision.transforms as transforms
    except ImportError as exc:
        raise RuntimeError("MNIST/CIFAR-10 support requires torchvision") from exc

    transform = transforms.Compose([transforms.ToTensor()])
    if name == "mnist":
        train = torchvision.datasets.MNIST(str(data_dir), train=True, download=True, transform=transform)
        test = torchvision.datasets.MNIST(str(data_dir), train=False, download=True, transform=transform)
    elif name == "cifar10":
        train = torchvision.datasets.CIFAR10(str(data_dir), train=True, download=True, transform=transform)
        test = torchvision.datasets.CIFAR10(str(data_dir), train=False, download=True, transform=transform)
    else:
        raise ValueError("dataset must be synthetic, nonlinear, mnist, or cifar10")
    return train, test


def limit_dataset(dataset: Dataset, sample_count: int | None, seed: int) -> Dataset:
    if sample_count is None:
        return dataset
    if isinstance(sample_count, bool) or not isinstance(sample_count, int) or sample_count <= 0:
        raise ValueError("sample_count must be a positive integer")
    if sample_count >= dataset_size(dataset):
        return dataset
    indices = random.Random(seed).sample(range(dataset_size(dataset)), sample_count)
    return Subset(dataset, indices)


class TinyClassifier(nn.Module):
    def __init__(self, channels: int = 1, classes: int = 2) -> None:
        super().__init__()
        self.network = nn.Sequential(
            nn.Conv2d(channels, 8, 3, padding=1),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d((4, 4)),
            nn.Flatten(),
            nn.Linear(8 * 4 * 4, 16),
            nn.ReLU(),
            nn.Linear(16, classes),
        )

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        return self.network(inputs)


def feasible_bounds(images: torch.Tensor, epsilon: float):
    lower = torch.maximum(torch.zeros_like(images), images - epsilon)
    upper = torch.minimum(torch.ones_like(images), images + epsilon)
    return lower, upper


def fgsm_attack(model: nn.Module, images: torch.Tensor, labels: torch.Tensor, epsilon: float) -> torch.Tensor:
    model.eval()
    examples = images.detach().clone().requires_grad_(True)
    loss = nn.functional.cross_entropy(model(examples), labels)
    gradient = torch.autograd.grad(loss, examples)[0]
    candidate = examples.detach() + epsilon * gradient.sign()
    return torch.maximum(images - epsilon, torch.minimum(images + epsilon, candidate)).clamp(0.0, 1.0)


def pgd_attack(
    model: nn.Module,
    images: torch.Tensor,
    labels: torch.Tensor,
    epsilon: float,
    alpha: float,
    steps: int,
    restarts: int = 1,
    targeted: bool = False,
    random_seed: int | None = None,
) -> torch.Tensor:
    model.eval()
    lower, upper = feasible_bounds(images, epsilon)
    best = images.detach().clone()
    best_loss = torch.full((images.size(0),), -torch.inf, device=images.device)
    generator = None
    if random_seed is not None:
        generator = torch.Generator(device=images.device).manual_seed(random_seed)

    for restart in range(restarts):
        if restart == 0:
            adversarial = images.detach().clone()
        else:
            random_start = torch.rand(
                images.shape,
                dtype=images.dtype,
                device=images.device,
                generator=generator,
            )
            adversarial = lower + random_start * (upper - lower)
        adversarial = adversarial.clamp(0.0, 1.0)
        adversarial.requires_grad_(True)

        targets = labels if targeted else labels
        for _ in range(steps):
            loss = nn.functional.cross_entropy(model(adversarial), targets, reduction="none")
            gradient = torch.autograd.grad(loss.sum(), adversarial)[0]
            sign = gradient.sign()
            adversarial = adversarial.detach()
            if targeted:
                adversarial = adversarial - alpha * sign
            else:
                adversarial = adversarial + alpha * sign
            adversarial = torch.maximum(lower, torch.minimum(upper, adversarial)).clamp(0.0, 1.0)
            adversarial.requires_grad_(True)

        final_loss = nn.functional.cross_entropy(model(adversarial), targets, reduction="none")
        if targeted:
            final_loss = -final_loss
        better = final_loss > best_loss
        best = torch.where(better[:, None, None, None], adversarial.detach(), best)
        best_loss = torch.maximum(best_loss, final_loss)

    return best


def spsa_attack(
    model: nn.Module,
    images: torch.Tensor,
    labels: torch.Tensor,
    epsilon: float,
    alpha: float,
    steps: int,
    directions: int = 4,
    delta: float | None = None,
) -> torch.Tensor:
    if steps <= 0 or directions <= 0:
        raise ValueError("SPSA steps and directions must be positive")
    if not math.isfinite(epsilon) or epsilon < 0:
        raise ValueError("epsilon must be finite and non-negative")
    if not math.isfinite(alpha) or alpha < 0:
        raise ValueError("alpha must be finite and non-negative")
    if delta is not None and (not math.isfinite(delta) or delta <= 0):
        raise ValueError("SPSA delta must be finite and positive")

    model.eval()
    lower, upper = feasible_bounds(images, epsilon)
    delta = delta if delta is not None else max(epsilon / 10, 1e-3)
    adversarial = lower + torch.rand_like(images) * (upper - lower)
    best = adversarial.detach().clone()
    with torch.no_grad():
        best_loss = nn.functional.cross_entropy(model(best), labels, reduction="none")
        for _ in range(steps):
            gradient = torch.zeros_like(adversarial)
            for _ in range(directions):
                direction = torch.empty_like(images).bernoulli_(0.5).mul_(2).sub_(1)
                plus = torch.maximum(lower, torch.minimum(upper, adversarial + delta * direction))
                minus = torch.maximum(lower, torch.minimum(upper, adversarial - delta * direction))
                difference = (
                    nn.functional.cross_entropy(model(plus), labels, reduction="none")
                    - nn.functional.cross_entropy(model(minus), labels, reduction="none")
                ) / (2 * delta)
                gradient.add_(difference.view(-1, *([1] * (images.ndim - 1))) * direction)
            gradient.div_(directions)
            candidate = torch.maximum(lower, torch.minimum(upper, adversarial + alpha * gradient.sign()))
            candidate_loss = nn.functional.cross_entropy(model(candidate), labels, reduction="none")
            better = candidate_loss > best_loss
            best = torch.where(better.view(-1, *([1] * (images.ndim - 1))), candidate, best)
            best_loss = torch.maximum(best_loss, candidate_loss)
            adversarial = candidate
    return best.detach()


def attack_success(predictions: torch.Tensor, attacked: torch.Tensor, labels: torch.Tensor) -> float:
    initially_correct = predictions == labels
    denominator = int(initially_correct.sum())
    if denominator == 0:
        return 0.0
    return int((initially_correct & (attacked != labels)).sum()) / denominator


def targeted_success(
    clean_predictions: torch.Tensor,
    attacked_predictions: torch.Tensor,
    labels: torch.Tensor,
    target_labels: torch.Tensor,
) -> float:
    initially_correct = clean_predictions.eq(labels)
    denominator = int(initially_correct.sum())
    if denominator == 0:
        return 0.0
    successful_targets = initially_correct & attacked_predictions.eq(target_labels)
    return int(successful_targets.sum()) / denominator


def expected_calibration_error(labels: torch.Tensor, logits: torch.Tensor, bins: int = 10) -> float:
    probabilities = logits.softmax(dim=1)
    confidence, predictions = probabilities.max(dim=1)
    correctness = predictions.eq(labels).float()
    ece = 0.0
    for index in range(bins):
        low = index / bins
        high = (index + 1) / bins
        mask = (confidence > low) & (confidence <= high)
        if mask.any():
            ece += float(mask.float().mean()) * abs(float(correctness[mask].mean()) - float(confidence[mask].mean()))
    return ece


def top_k_accuracy(logits: torch.Tensor, labels: torch.Tensor, k: int = 5) -> float:
    k = min(k, logits.size(1))
    top_k = logits.topk(k, dim=1).indices
    return float(top_k.eq(labels[:, None]).any(dim=1).float().mean())


def train_model(
    model: nn.Module,
    loader: Iterable,
    epochs: int,
    learning_rate: float,
    robust: bool,
    epsilon: float,
    pgd_steps: int,
) -> list[float]:
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
    losses: list[float] = []
    for _ in range(epochs):
        model.train()
        epoch_loss = 0.0
        count = 0
        for images, labels in loader:
            images = images.to(device)
            labels = labels.to(device)
            optimizer.zero_grad(set_to_none=True)
            if robust:
                examples = pgd_attack(
                    model,
                    images,
                    labels,
                    epsilon,
                    max(epsilon * 0.25, 1e-4),
                    pgd_steps,
                )
            else:
                examples = images
            loss = nn.functional.cross_entropy(model(examples), labels)
            if not torch.isfinite(loss):
                raise RuntimeError("non-finite training loss")
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), 5.0)
            optimizer.step()
            epoch_loss += float(loss.detach())
            count += 1
        losses.append(epoch_loss / max(count, 1))
    return losses


def evaluate(
    model: nn.Module,
    loader: Iterable,
    epsilon: float,
    pgd_steps: int,
    pgd_restarts: int = 3,
    spsa_steps: int = 5,
    spsa_directions: int = 4,
) -> dict[str, float]:
    if pgd_steps <= 0 or pgd_restarts <= 0:
        raise ValueError("evaluation PGD steps and restarts must be positive")
    if spsa_steps <= 0 or spsa_directions <= 0:
        raise ValueError("SPSA steps and directions must be positive")
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)
    model.eval()
    clean_logits = []
    labels_all = []
    fgsm_logits = []
    pgd_logits = []
    restarted_logits = []
    targeted_logits = []
    spsa_logits = []

    for images, labels in loader:
        images = images.to(device)
        labels = labels.to(device)
        with torch.no_grad():
            clean_logits.append(model(images).detach())
        labels_all.append(labels)

        fgsm_logits.append(model(fgsm_attack(model, images, labels, epsilon)).detach())
        alpha = max(2.5 * epsilon / pgd_steps, 1e-4)
        pgd_logits.append(
            model(
                pgd_attack(
                    model,
                    images,
                    labels,
                    epsilon,
                    alpha,
                    pgd_steps,
                )
            ).detach()
        )
        restarted_logits.append(
            model(
                pgd_attack(
                    model,
                    images,
                    labels,
                    epsilon,
                    alpha,
                    pgd_steps,
                    restarts=pgd_restarts,
                )
            ).detach()
        )
        targets = (labels + 1) % logits_classes(clean_logits[-1])
        targeted_logits.append(
            model(
                pgd_attack(
                    model,
                    images,
                    targets,
                    epsilon,
                    alpha,
                    pgd_steps,
                    restarts=pgd_restarts,
                    targeted=True,
                )
            ).detach()
        )
        spsa_logits.append(
            model(
                spsa_attack(
                    model,
                    images,
                    labels,
                    epsilon,
                    max(2.5 * epsilon / spsa_steps, 1e-4),
                    spsa_steps,
                    directions=spsa_directions,
                )
            ).detach()
        )

    clean = torch.cat(clean_logits)
    fgsm = torch.cat(fgsm_logits)
    pgd = torch.cat(pgd_logits)
    restarted = torch.cat(restarted_logits)
    targeted = torch.cat(targeted_logits)
    spsa = torch.cat(spsa_logits)
    labels = torch.cat(labels_all)
    targeted_labels = (labels + 1) % clean.size(1)

    return {
        "clean_accuracy": float(clean.argmax(dim=1).eq(labels).float().mean()),
        "attack_accuracy": float(pgd.argmax(dim=1).eq(labels).float().mean()),
        "attack_success": attack_success(clean.argmax(dim=1), pgd.argmax(dim=1), labels),
        "fgsm_accuracy": float(fgsm.argmax(dim=1).eq(labels).float().mean()),
        "pgd_restarts_accuracy": float(restarted.argmax(dim=1).eq(labels).float().mean()),
        "targeted_success": targeted_success(
            clean.argmax(dim=1),
            targeted.argmax(dim=1),
            labels,
            targeted_labels,
        ),
        "spsa_accuracy": float(spsa.argmax(dim=1).eq(labels).float().mean()),
        "clean_ece": expected_calibration_error(labels, clean),
        "attack_ece": expected_calibration_error(labels, pgd),
        "top1": float(clean.argmax(dim=1).eq(labels).float().mean()),
        "top5": top_k_accuracy(clean, labels, 5),
    }


def logits_classes(logits: torch.Tensor) -> int:
    return logits.size(1)


def epsilon_sweep(
    model: nn.Module,
    loader: Iterable,
    epsilons: list[float],
    pgd_steps: int,
    pgd_restarts: int = 3,
    spsa_steps: int = 5,
    spsa_directions: int = 4,
) -> dict[str, dict[str, float]]:
    sweep: dict[str, dict[str, float]] = {}
    for epsilon in epsilons:
        metrics = evaluate(
            model,
            loader,
            epsilon,
            pgd_steps,
            pgd_restarts=pgd_restarts,
            spsa_steps=spsa_steps,
            spsa_directions=spsa_directions,
        )
        sweep[f"{epsilon:.6f}"] = {
            "clean_accuracy": float(metrics["clean_accuracy"]),
            "attack_accuracy": float(metrics["attack_accuracy"]),
            "attack_success": float(metrics["attack_success"]),
            "spsa_accuracy": float(metrics["spsa_accuracy"]),
        }
    return sweep


def transfer_check(
    source: nn.Module,
    target: nn.Module,
    loader: Iterable,
    epsilon: float,
    pgd_steps: int,
    restarts: int = 3,
    seed: int = 0,
) -> dict[str, float]:
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    source.to(device)
    target.to(device)
    source.eval()
    target.eval()
    transfer_correct = 0
    whitebox_correct = 0
    total = 0

    for batch_index, (images, labels) in enumerate(loader):
        images = images.to(device)
        labels = labels.to(device)
        alpha = max(2.5 * epsilon / pgd_steps, 1e-4)
        random_seed = seed + batch_index
        transferred = pgd_attack(
            source,
            images,
            labels,
            epsilon,
            alpha,
            pgd_steps,
            restarts=restarts,
            random_seed=random_seed,
        )
        whitebox = pgd_attack(
            target,
            images,
            labels,
            epsilon,
            alpha,
            pgd_steps,
            restarts=restarts,
            random_seed=random_seed,
        )
        transfer_correct += int(target(transferred).argmax(dim=1).eq(labels).sum())
        whitebox_correct += int(target(whitebox).argmax(dim=1).eq(labels).sum())
        total += labels.numel()

    transfer_accuracy = transfer_correct / total
    whitebox_accuracy = whitebox_correct / total
    return {
        "target_whitebox_attack_accuracy": whitebox_accuracy,
        "target_transfer_attack_accuracy": transfer_accuracy,
        "gradient_masking_gap": whitebox_accuracy - transfer_accuracy,
    }


def run_benchmark(
    seed: int = 20261210,
    epsilon: float = 8 / 255,
    epochs: int = 3,
    pgd_steps: int = 5,
    epsilons: list[float] | None = None,
    dataset: str = "synthetic",
    nonlinear: bool = False,
    checkpoint_dir: Path | None = None,
    data_dir: Path = Path("build/adversarial-data"),
    train_samples: int | None = None,
    test_samples: int | None = None,
    evaluation_pgd_steps: int = 20,
    evaluation_pgd_restarts: int = 3,
    spsa_steps: int = 5,
    spsa_directions: int = 4,
) -> BenchmarkResult:
    if evaluation_pgd_steps <= 0 or evaluation_pgd_restarts <= 0:
        raise ValueError("evaluation PGD steps and restarts must be positive")
    if spsa_steps <= 0 or spsa_directions <= 0:
        raise ValueError("SPSA steps and directions must be positive")
    seed_everything(seed)
    if dataset in ("synthetic", "nonlinear"):
        train_dataset, test_dataset = synthetic_dataset(
            seed=seed,
            nonlinear=(dataset == "nonlinear" or nonlinear),
        )
        channels = 1
        classes = 2
        dataset_split = "seeded independent synthetic train/test samples"
    elif dataset == "digits":
        train_dataset, test_dataset = sklearn_digits_dataset(seed)
        channels = 1
        classes = 10
        dataset_split = "seeded stratified 80/20 split of scikit-learn load_digits"
    else:
        train_dataset, test_dataset = torchvision_dataset(dataset, data_dir)
        channels = 1 if dataset == "mnist" else 3
        classes = 10
        dataset_split = f"official {dataset.upper()} train/test splits"

    train_dataset = limit_dataset(train_dataset, train_samples, seed)
    test_dataset = limit_dataset(test_dataset, test_samples, seed + 1)
    train_loader = DataLoader(train_dataset, batch_size=64, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=64, shuffle=False)

    baseline = TinyClassifier(channels=channels, classes=classes)
    train_model(baseline, train_loader, epochs, 1e-3, False, epsilon, pgd_steps)
    baseline_metrics = evaluate(
        baseline,
        test_loader,
        epsilon,
        evaluation_pgd_steps,
        pgd_restarts=evaluation_pgd_restarts,
        spsa_steps=spsa_steps,
        spsa_directions=spsa_directions,
    )

    robust = TinyClassifier(channels=channels, classes=classes)
    train_model(robust, train_loader, epochs, 1e-3, True, epsilon, pgd_steps)
    robust_metrics = evaluate(
        robust,
        test_loader,
        epsilon,
        evaluation_pgd_steps,
        pgd_restarts=evaluation_pgd_restarts,
        spsa_steps=spsa_steps,
        spsa_directions=spsa_directions,
    )

    if checkpoint_dir:
        checkpoint_dir.mkdir(parents=True, exist_ok=True)
        torch.save(baseline.state_dict(), checkpoint_dir / f"baseline-seed-{seed}.pt")
        torch.save(robust.state_dict(), checkpoint_dir / f"robust-seed-{seed}.pt")

    sweep_epsilons = epsilons or [0.0, epsilon / 2, epsilon, epsilon * 2]
    sweep = {
        "baseline": epsilon_sweep(
            baseline,
            test_loader,
            sweep_epsilons,
            evaluation_pgd_steps,
            pgd_restarts=evaluation_pgd_restarts,
            spsa_steps=spsa_steps,
            spsa_directions=spsa_directions,
        ),
        "robust": epsilon_sweep(
            robust,
            test_loader,
            sweep_epsilons,
            evaluation_pgd_steps,
            pgd_restarts=evaluation_pgd_restarts,
            spsa_steps=spsa_steps,
            spsa_directions=spsa_directions,
        ),
    }
    transfer = transfer_check(
        baseline,
        robust,
        test_loader,
        epsilon,
        evaluation_pgd_steps,
        restarts=evaluation_pgd_restarts,
        seed=seed,
    )

    return BenchmarkResult(
        seed=seed,
        epsilon=epsilon,
        dataset=dataset,
        dataset_split=dataset_split,
        epochs=epochs,
        train_samples=dataset_size(train_dataset),
        test_samples=dataset_size(test_dataset),
        baseline_clean_accuracy=baseline_metrics["clean_accuracy"],
        baseline_attack_accuracy=baseline_metrics["attack_accuracy"],
        robust_clean_accuracy=robust_metrics["clean_accuracy"],
        robust_attack_accuracy=robust_metrics["attack_accuracy"],
        baseline_attack_success=baseline_metrics["attack_success"],
        robust_attack_success=robust_metrics["attack_success"],
        baseline_fgsm_accuracy=baseline_metrics["fgsm_accuracy"],
        robust_fgsm_accuracy=robust_metrics["fgsm_accuracy"],
        baseline_pgd_restarts_accuracy=baseline_metrics["pgd_restarts_accuracy"],
        robust_pgd_restarts_accuracy=robust_metrics["pgd_restarts_accuracy"],
        baseline_targeted_success=baseline_metrics["targeted_success"],
        robust_targeted_success=robust_metrics["targeted_success"],
        baseline_spsa_accuracy=baseline_metrics["spsa_accuracy"],
        robust_spsa_accuracy=robust_metrics["spsa_accuracy"],
        baseline_clean_ece=baseline_metrics["clean_ece"],
        baseline_attack_ece=baseline_metrics["attack_ece"],
        robust_clean_ece=robust_metrics["clean_ece"],
        robust_attack_ece=robust_metrics["attack_ece"],
        train_pgd_steps=pgd_steps,
        evaluation_pgd_steps=evaluation_pgd_steps,
        evaluation_pgd_restarts=evaluation_pgd_restarts,
        spsa_steps=spsa_steps,
        spsa_directions=spsa_directions,
        epsilon_sweep=sweep,
        gradient_masking_check=transfer,
        threat_model=(
            f"train: PGD-{pgd_steps}; eval: white-box PGD-{evaluation_pgd_steps} "
            f"with {evaluation_pgd_restarts} restarts plus SPSA-{spsa_steps}x{spsa_directions}; "
            "L-infinity pixels in [0,1]"
        ),
    )


def aggregate_results(results: list[dict]) -> dict:
    if not results:
        return {}
    numeric_fields = [
        "baseline_clean_accuracy",
        "baseline_attack_accuracy",
        "robust_clean_accuracy",
        "robust_attack_accuracy",
        "baseline_attack_success",
        "robust_attack_success",
        "baseline_fgsm_accuracy",
        "robust_fgsm_accuracy",
        "baseline_pgd_restarts_accuracy",
        "robust_pgd_restarts_accuracy",
        "baseline_targeted_success",
        "robust_targeted_success",
        "baseline_spsa_accuracy",
        "robust_spsa_accuracy",
        "baseline_clean_ece",
        "baseline_attack_ece",
        "robust_clean_ece",
        "robust_attack_ece",
    ]
    summary = {}
    for field in numeric_fields:
        values = [float(result[field]) for result in results]
        summary[field] = {
            "mean": statistics.fmean(values),
            "stdev": statistics.pstdev(values),
            "worst": min(values),
            "best": max(values),
        }
    return summary


def write_csv(path: Path, results: list[dict]) -> None:
    if not results:
        return
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(results[0]))
        writer.writeheader()
        for result in results:
            row = result.copy()
            row["epsilon_sweep"] = json.dumps(row["epsilon_sweep"])
            row["gradient_masking_check"] = json.dumps(row["gradient_masking_check"])
            writer.writerow(row)


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", nargs="+", type=int, default=[20261210])
    parser.add_argument("--epsilon", type=float, default=8 / 255)
    parser.add_argument("--epsilons", nargs="+", type=float)
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--pgd-steps", type=int, default=5)
    parser.add_argument("--eval-pgd-steps", type=int, default=20)
    parser.add_argument("--eval-pgd-restarts", type=int, default=3)
    parser.add_argument("--spsa-steps", type=int, default=5)
    parser.add_argument("--spsa-directions", type=int, default=4)
    parser.add_argument(
        "--dataset",
        choices=["synthetic", "nonlinear", "digits", "mnist", "cifar10"],
        default="synthetic",
    )
    parser.add_argument("--data-dir", type=Path, default=Path("build/adversarial-data"))
    parser.add_argument("--train-samples", type=int)
    parser.add_argument("--test-samples", type=int)
    parser.add_argument("--checkpoint-dir", type=Path)
    parser.add_argument("--json-output", type=Path)
    parser.add_argument("--csv-output", type=Path)
    args = parser.parse_args()

    results = [
        asdict(
            run_benchmark(
                seed,
                args.epsilon,
                args.epochs,
                args.pgd_steps,
                epsilons=args.epsilons,
                dataset=args.dataset,
                checkpoint_dir=args.checkpoint_dir,
                data_dir=args.data_dir,
                train_samples=args.train_samples,
                test_samples=args.test_samples,
                evaluation_pgd_steps=args.eval_pgd_steps,
                evaluation_pgd_restarts=args.eval_pgd_restarts,
                spsa_steps=args.spsa_steps,
                spsa_directions=args.spsa_directions,
            )
        )
        for seed in args.seeds
    ]
    payload = {"runs": results, "aggregate": aggregate_results(results)} if len(results) > 1 else results[0]
    print(json.dumps(payload, indent=2))
    if args.json_output:
        write_json(args.json_output, payload)
    if args.csv_output:
        args.csv_output.parent.mkdir(parents=True, exist_ok=True)
        write_csv(args.csv_output, results)


if __name__ == "__main__":
    main()
