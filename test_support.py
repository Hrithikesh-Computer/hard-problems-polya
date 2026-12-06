import itertools
import random
from typing import Iterable, Sequence, TypeVar

T = TypeVar("T")


def randomized(seed: int = 0) -> random.Random:
    return random.Random(seed)


def permutations(values: Sequence[T]) -> Iterable[tuple[T, ...]]:
    yield from itertools.permutations(values)


def combinations(values: Sequence[T], r: int) -> Iterable[tuple[T, ...]]:
    yield from itertools.combinations(values, r)
