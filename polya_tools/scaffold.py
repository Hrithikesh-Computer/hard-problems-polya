import argparse
import json
import re
from datetime import date
from pathlib import Path

PLATFORMS = (
    "leetcode",
    "project-euler",
    "kattis",
    "codeforces",
    "atcoder",
    "cses",
)
IDENTIFIER_PATTERN = re.compile(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*\Z")
SLUG_PATTERN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
DEFAULT_TEMPLATE = Path(__file__).parent / "templates" / "TEMPLATE.md"


def create_problem(
    root: Path,
    template_path: Path,
    platform: str,
    problem_id: str,
    slug: str,
    difficulty: str,
    source: str = "",
    tags: list[str] | None = None,
    constraints: str = "",
    hint_level: int = 0,
    review_date: str = "",
) -> Path:
    """Create a metadata-filled problem notes file from the repository template."""
    if platform not in PLATFORMS:
        raise ValueError(f"Unsupported platform: {platform}")
    if not IDENTIFIER_PATTERN.fullmatch(problem_id):
        raise ValueError("problem_id must contain only letters, digits, or hyphens")
    if not SLUG_PATTERN.fullmatch(slug):
        raise ValueError("slug must be lowercase words separated by hyphens")
    if not 0 <= hint_level <= 4:
        raise ValueError("hint_level must be between 0 and 4")
    if review_date:
        date.fromisoformat(review_date)

    destination = root / platform / f"{problem_id}-{slug}"
    if destination.exists():
        raise FileExistsError(f"Problem folder already exists: {destination}")

    values = {
        "platform": json.dumps(platform),
        "source": json.dumps(source),
        "difficulty": json.dumps(difficulty),
        "tags": json.dumps([tag.strip() for tag in tags or [] if tag.strip()]),
        "constraints": json.dumps(constraints),
        "hint_level": str(hint_level),
        "review_date": json.dumps(review_date),
    }
    notes = template_path.read_text(encoding="utf-8")
    for key, value in values.items():
        notes = notes.replace("{{" + key + "}}", value)
    notes = notes.replace("<Problem title>", slug.replace("-", " ").title())

    destination.mkdir(parents=True)
    (destination / "notes.md").write_text(notes, encoding="utf-8")
    return destination / "notes.md"


def main(argv: list[str] | None = None, *, root: Path | None = None) -> int:
    """Run the problem scaffold command."""
    repository_root = root or Path.cwd()
    parser = argparse.ArgumentParser(description="Create a metadata-filled problem notes file.")
    parser.add_argument("platform", choices=PLATFORMS)
    parser.add_argument("problem_id")
    parser.add_argument("slug")
    parser.add_argument("--difficulty", default="Unrated")
    parser.add_argument("--source", default="")
    parser.add_argument("--tags", nargs="*", default=[])
    parser.add_argument("--constraints", default="")
    parser.add_argument("--hint-level", type=int, default=0)
    parser.add_argument("--review-date", default="")
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    arguments = parser.parse_args(argv)

    try:
        notes_path = create_problem(
            root=repository_root,
            template_path=arguments.template,
            platform=arguments.platform,
            problem_id=arguments.problem_id,
            slug=arguments.slug,
            difficulty=arguments.difficulty,
            source=arguments.source,
            tags=arguments.tags,
            constraints=arguments.constraints,
            hint_level=arguments.hint_level,
            review_date=arguments.review_date,
        )
    except (FileExistsError, ValueError) as error:
        parser.error(str(error))

    print(f"Created {notes_path.relative_to(repository_root)}")
    print("Add solution.py, brute.py, and a differential test when the problem interface is clear.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
