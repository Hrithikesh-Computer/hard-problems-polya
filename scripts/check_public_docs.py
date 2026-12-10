import ast
import sys
from pathlib import Path


def missing_public_docstrings(root: str) -> list[str]:
    """Return public functions and classes in Python files that lack docstrings."""
    missing: list[str] = []
    root_path = Path(root)
    for path in sorted(root_path.rglob("*.py")):
        if any(part.startswith(".") or part == "__pycache__" for part in path.parts):
            continue
        if path.name.startswith("test_") or path.name in {"brute.py", "solution.py"}:
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except SyntaxError:
            continue
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                if node.name.startswith("_"):
                    continue
                if ast.get_docstring(node) is None:
                    missing.append(f"{path}:{node.lineno}:{node.name}")
    return missing


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) == 2 else "."
    failures = missing_public_docstrings(root)
    if failures:
        print("Missing public docstrings:")
        print("\n".join(failures))
        raise SystemExit(1)
