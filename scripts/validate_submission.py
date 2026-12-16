from polya_tools.submission import validate_main, validate_rows

__all__ = ["main", "validate_main", "validate_rows"]


def main() -> int:
    """Run the legacy submission-validation command."""
    return validate_main()


if __name__ == "__main__":
    raise SystemExit(main())
