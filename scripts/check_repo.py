import subprocess
import sys

COMMANDS = (
    ("compileall", [sys.executable, "-m", "compileall", "-q", "."]),
    ("ruff", [sys.executable, "-m", "ruff", "check", "."]),
    ("pytest", [sys.executable, "-m", "pytest", "--cov=.", "--cov-report=term-missing", "-q"]),
)


def main() -> int:
    for name, command in COMMANDS:
        print(f"== {name} ==")
        result = subprocess.run(command, check=False)
        if result.returncode:
            return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
