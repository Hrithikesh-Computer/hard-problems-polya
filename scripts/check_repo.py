import subprocess
import sys

COMMANDS = (
    ("compileall", [sys.executable, "-m", "compileall", "-q", "."]),
    ("ruff", [sys.executable, "-m", "ruff", "check", "."]),
    ("pytest", [sys.executable, "-m", "pytest", "--cov=.", "--cov-report=term-missing", "-q"]),
)
COMMAND_TIMEOUT_SECONDS = 300


def main() -> int:
    """Run repository compile, lint, and test checks in sequence."""
    for name, command in COMMANDS:
        print(f"== {name} ==")
        try:
            result = subprocess.run(command, check=False, timeout=COMMAND_TIMEOUT_SECONDS)
        except subprocess.TimeoutExpired:
            print(f"{name} timed out after {COMMAND_TIMEOUT_SECONDS} seconds", file=sys.stderr)
            return 124
        if result.returncode:
            return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
