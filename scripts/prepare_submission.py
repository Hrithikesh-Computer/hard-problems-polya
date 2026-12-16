from polya_tools.submission import prepare_main, prepare_submission

__all__ = ["main", "prepare_main", "prepare_submission"]


def main() -> int:
    """Run the legacy submission-template command."""
    return prepare_main()


if __name__ == "__main__":
    raise SystemExit(main())
