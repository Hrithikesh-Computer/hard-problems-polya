from pathlib import Path

import pytest

from scripts.new_problem import create_problem


def test_create_problem_populates_metadata(tmp_path: Path) -> None:
    template_path = tmp_path / "TEMPLATE.md"
    template_path.write_text(
        "---\nplatform: {{platform}}\nsource: {{source}}\ndifficulty: {{difficulty}}\n"
        "tags: {{tags}}\nconstraints: {{constraints}}\nhint_level: {{hint_level}}\n"
        "review_date: {{review_date}}\n---\n# <Problem title>\n",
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
