from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ai.pytorch_foundations.training import ExperimentConfig, seed_everything


def main() -> None:
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    seed_everything(seed)
    print(json.dumps({'seed': seed, 'status': 'ready', 'next': 'configure model and loader'}))


if __name__ == '__main__':
    main()
