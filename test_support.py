import importlib.util
import itertools
import random
from pathlib import Path
from types import ModuleType
from typing import Iterable, Sequence, TypeVar

T = TypeVar("T")
REPO_ROOT = Path(__file__).resolve().parent


def load_module(name: str, relative_path: str) -> ModuleType:
    portable_path = relative_path.replace("\\", "/")
    path = (REPO_ROOT / portable_path).resolve()
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def randomized(seed: int = 0) -> random.Random:
    return random.Random(seed)


def permutations(values: Sequence[T]) -> Iterable[tuple[T, ...]]:
    yield from itertools.permutations(values)


def combinations(values: Sequence[T], r: int) -> Iterable[tuple[T, ...]]:
    yield from itertools.combinations(values, r)
