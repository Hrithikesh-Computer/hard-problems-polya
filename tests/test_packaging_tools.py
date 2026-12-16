from pathlib import Path

from polya_tools.dashboard import main as dashboard_main
from polya_tools.scaffold import main as scaffold_main
from polya_tools.submission import prepare_main, validate_main
from scripts.generate_dashboard import render_dashboard as legacy_render_dashboard
from scripts.new_problem import create_problem as legacy_create_problem
from scripts.validate_submission import validate_rows as legacy_validate_rows


def test_dashboard_cli_uses_current_directory_and_preserves_legacy_import() -> None:
    assert legacy_render_dashboard is not None
    assert legacy_create_problem is not None
    assert legacy_validate_rows is not None


def test_dashboard_cli_updates_and_checks_working_tree(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "README.md").write_text(
        "Before\n<!-- tracker-dashboard:start -->\n<!-- tracker-dashboard:end -->\nAfter\n",
        encoding="utf-8",
    )
    (tmp_path / "tracker.md").write_text(
        "| # | Platform | Problem | Rating | Tags | Started | Last worked | Hint level | Next review | Status |\n"
        "|---|---|---|---|---|---|---|---|---|---|\n",
        encoding="utf-8",
    )

    assert dashboard_main(["--check"]) == 1
    assert dashboard_main([]) == 0
    assert dashboard_main(["--check"]) == 0


def test_scaffold_cli_uses_packaged_template(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    package_template = Path(__file__).resolve().parents[1] / "polya_tools" / "templates" / "TEMPLATE.md"
    repository_template = Path(__file__).resolve().parents[1] / "TEMPLATE.md"

    assert package_template.read_text(encoding="utf-8") == repository_template.read_text(encoding="utf-8")
    assert scaffold_main(["leetcode", "123", "sample-problem", "--difficulty", "Hard"]) == 0
    notes = tmp_path / "leetcode" / "123-sample-problem" / "notes.md"
    assert notes.is_file()
    assert "## Use-Case Story" in notes.read_text(encoding="utf-8")


def test_submission_cli_entry_points(tmp_path: Path) -> None:
    submission = tmp_path / "submission.csv"
    assert prepare_main([str(submission), "--id-column", "sample_id", "--prediction-column", "label"]) == 0
    assert submission.read_text(encoding="utf-8") == "sample_id,label\n"

    submission.write_text("sample_id,label\n1,yes\n", encoding="utf-8")
    assert validate_main([str(submission), "sample_id,label"]) == 0
