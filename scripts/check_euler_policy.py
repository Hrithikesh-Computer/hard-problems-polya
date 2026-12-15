import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_EXTENSIONS = {".py", ".md", ".txt", ".rst"}


def find_public_euler_content(root: Path) -> list[Path]:
    """Return public text files for Project Euler problems numbered above 100."""
    euler_root = root / "project-euler"
    violations: list[Path] = []
    if not euler_root.exists():
        return violations
    for folder in euler_root.iterdir():
        if not folder.is_dir():
            continue
        prefix = folder.name.split("-", 1)[0]
        if not prefix.isdigit():
            continue
        problem_number = int(prefix)
        if problem_number <= 100:
            continue
        for path in folder.rglob("*"):
            if path.is_file() and path.suffix.lower() in PUBLIC_EXTENSIONS:
                violations.append(path)
    return violations


def main(argv: list[str] | None = None) -> int:
    """Check the selected repository root for publishable Euler content above #100."""
    parser = argparse.ArgumentParser(description="Check public Project Euler compliance.")
    parser.add_argument("--root", type=Path, default=ROOT)
    arguments = parser.parse_args(argv)
    violations = find_public_euler_content(arguments.root)
    if violations:
        for path in violations:
            print(f"Public Project Euler content beyond #100: {path.relative_to(arguments.root)}")
        return 1
    print("No public Project Euler content beyond #100 found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
