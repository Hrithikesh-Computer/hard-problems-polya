import json
import platform
import sys
import time
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(repo_root))

from test_support import load_module  # noqa: E402


def run_experiment(seed: int, epochs: int = 1000) -> dict[str, int | float | str]:
    """Train and evaluate a seeded PyTorch XOR classifier."""
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise TypeError("seed must be an integer")
    if isinstance(epochs, bool) or not isinstance(epochs, int) or epochs <= 0:
        raise ValueError("epochs must be a positive integer")

    try:
        import torch
    except ImportError as exc:
        raise RuntimeError(f"PyTorch is unavailable in this environment: {exc}") from exc

    datasets = load_module("pytorch_datasets", "ai/pytorch-foundations/datasets.py")
    models = load_module("pytorch_models", "ai/pytorch-foundations/models.py")
    training = load_module("pytorch_training", "ai/pytorch-foundations/training.py")

    training.seed_everything(seed)
    loader = datasets.xor_loader(batch_size=4)
    model = models.MLP(input_size=2, hidden_size=8, output_size=2)
    started = time.perf_counter()
    losses = training.train_model(
        model=model,
        train_loader=loader,
        epochs=epochs,
        learning_rate=0.01,
        loss_function=torch.nn.CrossEntropyLoss(),
    )
    inputs = datasets.XORDataset().inputs
    targets = datasets.XORDataset().targets
    device = training.select_device()
    model.eval()
    with torch.no_grad():
        predictions = model(inputs.to(device)).argmax(dim=1).cpu()
    accuracy = float(predictions.eq(targets).float().mean())
    elapsed_seconds = time.perf_counter() - started

    return {
        "seed": seed,
        "status": "completed",
        "mean": 1.0 - accuracy,
        "accuracy": accuracy,
        "final_training_loss": losses[-1],
        "epochs": epochs,
        "sample_count": len(targets),
        "evaluation": "full XOR truth table; same four inputs used for training",
        "elapsed_seconds": elapsed_seconds,
        "command": f"python scripts/run_experiment.py {seed}",
        "hardware": platform.platform(),
        "python": platform.python_version(),
    }


def main() -> None:
    """Run the configured smoke experiment for one seed."""
    if len(sys.argv) > 2:
        raise SystemExit("usage: run_experiment.py [seed]")
    seed = int(sys.argv[1]) if len(sys.argv) == 2 else 0
    print(json.dumps(run_experiment(seed)))


if __name__ == "__main__":
    main()
