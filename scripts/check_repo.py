import subprocess
import sys

COMMANDS = (
    ("compileall", [sys.executable, "-m", "compileall", "-q", "."]),
    ("ruff", [sys.executable, "-m", "ruff", "check", "."]),
    ("format", [sys.executable, "-m", "ruff", "format", "--check", "."]),
    ("dashboard", [sys.executable, "scripts/generate_dashboard.py", "--check"]),
    ("tracker freshness", [sys.executable, "scripts/check_tracker_freshness.py"]),
    ("Euler policy", [sys.executable, "scripts/check_euler_policy.py"]),
    ("public docs", [sys.executable, "scripts/check_public_docs.py", "scripts"]),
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
