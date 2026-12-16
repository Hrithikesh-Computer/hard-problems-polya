from pathlib import Path

import pytest

from scripts.new_problem import create_problem


def test_create_problem_populates_metadata(tmp_path: Path) -> None:
    template_path = tmp_path / "TEMPLATE.md"
    template_path.write_text(
        "---\nplatform: {{platform}}\nsource: {{source}}\ndifficulty: {{difficulty}}\n"
        "tags: {{tags}}\nconstraints: {{constraints}}\nhint_level: {{hint_level}}\n"
        "review_date: {{review_date}}\n---\n# <Problem title>\n\n"
        "## Introduction\n\nWrite an introduction.\n\n"
        "## Use-Case Story\n\nDescribe a concrete scenario.\n\n"
        "## Problem Statement\n\n- **Inputs / data:**\n"
        "- **Required result / objective:**\n- **Constraints / evaluation criteria:**\n",
        encoding="utf-8",
    )

    notes_path = create_problem(
        root=tmp_path,
        template_path=template_path,
        platform="leetcode",
        problem_id="0042",
        slug="trapping-rain-water",
        difficulty="Hard",
        source="https://example.test/problem",
        tags=["two pointers", "stack"],
        constraints="1 <= n <= 10^5",
        hint_level=1,
        review_date="2026-12-14",
    )

    notes = notes_path.read_text(encoding="utf-8")
    assert notes_path == tmp_path / "leetcode" / "0042-trapping-rain-water" / "notes.md"
    assert 'source: "https://example.test/problem"' in notes
    assert 'tags: ["two pointers", "stack"]' in notes
    assert "hint_level: 1" in notes
    assert 'review_date: "2026-12-14"' in notes
    assert "# Trapping Rain Water" in notes
    assert "## Introduction" in notes
    assert "## Use-Case Story" in notes
    assert "## Problem Statement" in notes


def test_create_problem_refuses_to_overwrite(tmp_path: Path) -> None:
    template_path = tmp_path / "TEMPLATE.md"
    template_path.write_text("# <Problem title>", encoding="utf-8")
    destination = tmp_path / "leetcode" / "42-trapping-rain-water"
    destination.mkdir(parents=True)

    with pytest.raises(FileExistsError):
        create_problem(tmp_path, template_path, "leetcode", "42", "trapping-rain-water", "Hard")


@pytest.mark.parametrize("slug", ["Bad-Slug", "two words", "trailing-"])
def test_create_problem_rejects_invalid_slug(tmp_path: Path, slug: str) -> None:
    template_path = tmp_path / "TEMPLATE.md"
    template_path.write_text("# <Problem title>", encoding="utf-8")

    with pytest.raises(ValueError, match="slug"):
        create_problem(tmp_path, template_path, "leetcode", "42", slug, "Hard")


def test_all_problem_notes_have_introduction_story_and_statement() -> None:
    repository_root = Path(__file__).resolve().parents[1]
    notes_files = sorted(repository_root.rglob("notes.md"))

    assert notes_files
    for notes_path in notes_files:
        notes = notes_path.read_text(encoding="utf-8")
        if notes_path.relative_to(repository_root).as_posix() == ("leetcode/0004-median-of-two-sorted-arrays/notes.md"):
            assert "https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya" in notes, notes_path
            continue
        assert "## Introduction" in notes, notes_path
        assert "## Use-Case Story" in notes, notes_path
        assert "## Problem Statement" in notes, notes_path
        introduction = notes.split("## Introduction", 1)[1].split("## Use-Case Story", 1)[0].strip()
        story = notes.split("## Use-Case Story", 1)[1].split("## Problem Statement", 1)[0].strip()
        assert introduction, notes_path
        assert story, notes_path
        assert "- **Inputs / data:** " in notes, notes_path
        assert "- **Required result / objective:** " in notes, notes_path
        assert "- **Constraints / evaluation criteria:** " in notes, notes_path
