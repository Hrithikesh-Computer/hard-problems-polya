import pytest

from scripts.check_coverage import check_coverage


def test_check_coverage_accepts_threshold(tmp_path) -> None:
    report = tmp_path / "coverage.json"
    report.write_text('{"totals": {"percent_covered": 82.4}}', encoding="utf-8")

    assert check_coverage(str(report), 80.0)


def test_check_coverage_rejects_regression(tmp_path) -> None:
    report = tmp_path / "coverage.json"
    report.write_text('{"totals": {"percent_covered": 79.9}}', encoding="utf-8")

    with pytest.raises(RuntimeError, match="below minimum"):
        check_coverage(str(report), 80.0)
