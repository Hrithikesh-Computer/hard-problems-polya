from datetime import date

import pytest

from scripts.check_tracker_freshness import check_tracker, main, review_queue


def test_check_tracker_reports_past_attempted_reviews(tmp_path) -> None:
    tracker = tmp_path / "tracker.md"
    tracker.write_text(
        "| # | Platform | Problem | Rating | Tags | Started | Last worked | Hint level | Next review | Status |\n"
        "| 1 | LeetCode | A | Hard | dp | 2026-01-01 | 2026-01-02 | 0 | 2026-01-09 | Attempted |\n"
        "| 2 | LeetCode | B | Hard | dp | 2026-01-01 |  | 0 |  | Planned |\n",
        encoding="utf-8",
    )

    stale = check_tracker(str(tracker), date(2026, 1, 10))

    assert len(stale) == 1
    assert "| 1 | LeetCode | A |" in stale[0]


def test_check_tracker_accepts_future_review_dates(tmp_path) -> None:
    tracker = tmp_path / "tracker.md"
    tracker.write_text(
        "| # | Platform | Problem | Rating | Tags | Started | Last worked | Hint level | Next review | Status |\n"
        "| 1 | LeetCode | A | Hard | dp | 2026-01-01 | 2026-01-02 | 0 | 2026-01-11 | Attempted |\n",
        encoding="utf-8",
    )

    assert check_tracker(str(tracker), date(2026, 1, 10)) == []


def test_review_queue_includes_only_reviews_in_window(tmp_path) -> None:
    tracker = tmp_path / "tracker.md"
    tracker.write_text(
        "| # | Platform | Problem | Rating | Tags | Started | Last worked | Hint level | Next review | Status |\n"
        "| 1 | LeetCode | Due soon | Hard | dp | 2026-01-01 | 2026-01-02 | 0 | 2026-01-12 | Attempted |\n"
        "| 2 | LeetCode | Too late | Hard | dp | 2026-01-01 | 2026-01-02 | 0 | 2026-01-20 | Solved |\n"
        "| 3 | LeetCode | Past due | Hard | dp | 2026-01-01 | 2026-01-02 | 0 | 2026-01-09 | Re-solved |\n",
        encoding="utf-8",
    )

    queue = review_queue(str(tracker), date(2026, 1, 10), within_days=7)

    assert [item["review_date"] for item in queue] == [date(2026, 1, 12)]


def test_review_queue_rejects_negative_window(tmp_path) -> None:
    tracker = tmp_path / "tracker.md"
    tracker.write_text("", encoding="utf-8")

    with pytest.raises(ValueError):
        review_queue(str(tracker), date(2026, 1, 10), within_days=-1)


def test_main_reports_overdue_reviews_without_failing_by_default(tmp_path, monkeypatch, capsys) -> None:
    tracker = tmp_path / "tracker.md"
    tracker.write_text(
        "| # | Platform | Problem | Rating | Tags | Started | Last worked | Hint level | Next review | Status |\n"
        "| 1 | LeetCode | A | Hard | dp | 2026-01-01 | 2026-01-02 | 0 | 2026-01-09 | Attempted |\n",
        encoding="utf-8",
    )
    monkeypatch.chdir(tmp_path)

    result = main([], today=date(2026, 1, 10))

    output = capsys.readouterr().out
    assert result == 0
    assert "Overdue problem reviews: 1" in output
    assert "Advisory mode" in output
    assert "| 1 | LeetCode | A |" in output


def test_main_strict_mode_fails_when_reviews_are_overdue(tmp_path, monkeypatch, capsys) -> None:
    tracker = tmp_path / "tracker.md"
    tracker.write_text(
        "| # | Platform | Problem | Rating | Tags | Started | Last worked | Hint level | Next review | Status |\n"
        "| 1 | LeetCode | A | Hard | dp | 2026-01-01 | 2026-01-02 | 0 | 2026-01-09 | Attempted |\n",
        encoding="utf-8",
    )
    monkeypatch.chdir(tmp_path)

    result = main(["--strict"], today=date(2026, 1, 10))

    output = capsys.readouterr().out
    assert result == 1
    assert "Strict freshness check failed" in output


def test_main_strict_mode_passes_when_no_reviews_are_overdue(tmp_path, monkeypatch, capsys) -> None:
    tracker = tmp_path / "tracker.md"
    tracker.write_text(
        "| # | Platform | Problem | Rating | Tags | Started | Last worked | Hint level | Next review | Status |\n"
        "| 1 | LeetCode | A | Hard | dp | 2026-01-01 | 2026-01-02 | 0 | 2026-01-11 | Attempted |\n",
        encoding="utf-8",
    )
    monkeypatch.chdir(tmp_path)

    result = main(["--strict"], today=date(2026, 1, 10))

    assert result == 0
    assert "No overdue problem reviews." in capsys.readouterr().out
