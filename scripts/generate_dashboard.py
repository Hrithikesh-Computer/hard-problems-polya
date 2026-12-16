from pathlib import Path

from polya_tools.dashboard import (
    COLUMNS,
    CORE_PLATFORMS,
    END_MARKER,
    START_MARKER,
    STATUS_VALUES,
    parse_tracker,
    render_dashboard,
    update_dashboard,
)
from polya_tools.dashboard import (
    main as _main,
)

__all__ = [
    "COLUMNS",
    "CORE_PLATFORMS",
    "END_MARKER",
    "ROOT",
    "START_MARKER",
    "STATUS_VALUES",
    "main",
    "parse_tracker",
    "render_dashboard",
    "update_dashboard",
]

ROOT = Path(__file__).resolve().parents[1]


def main(argv: list[str] | None = None) -> int:
    """Run the repository dashboard command using the repository root by default."""
    return _main(argv, root=ROOT)


if __name__ == "__main__":
    raise SystemExit(main())
