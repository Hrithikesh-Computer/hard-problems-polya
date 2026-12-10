import json
import platform
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(repo_root))

from test_support import load_module  # noqa: E402

training = load_module("pytorch_training", "ai/pytorch-foundations/training.py")


def main() -> None:
    """Run the configured smoke experiment for one seed."""
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    training.seed_everything(seed)
    print(
        json.dumps(
            {
                "seed": seed,
                "status": "ready",
                "mean": 0.0,
                "command": f"python scripts/run_experiment.py {seed}",
                "hardware": platform.platform(),
                "python": platform.python_version(),
                "next": "configure model and loader",
            }
        )
    )


if __name__ == "__main__":
    main()
