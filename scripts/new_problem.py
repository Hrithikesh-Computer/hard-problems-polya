from pathlib import Path

from polya_tools.scaffold import (
    IDENTIFIER_PATTERN,
    PLATFORMS,
    SLUG_PATTERN,
    create_problem,
)
from polya_tools.scaffold import (
    main as _main,
)

__all__ = [
    "IDENTIFIER_PATTERN",
    "PLATFORMS",
    "ROOT",
    "SLUG_PATTERN",
    "create_problem",
    "main",
]

ROOT = Path(__file__).resolve().parents[1]


def main(argv: list[str] | None = None) -> int:
    """Run the repository scaffold command using the repository template."""
    return _main(argv, root=ROOT)


if __name__ == "__main__":
    raise SystemExit(main())
