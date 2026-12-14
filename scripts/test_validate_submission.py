import pytest

from scripts.validate_submission import validate_rows


def test_validate_rows_accepts_expected_columns_and_values(tmp_path) -> None:
    submission = tmp_path / "submission.csv"
    submission.write_text("Id,Prediction\n1,0.5\n", encoding="utf-8")

    assert validate_rows(str(submission), ["Id", "Prediction"])


def test_validate_rows_rejects_extra_values(tmp_path) -> None:
    submission = tmp_path / "submission.csv"
    submission.write_text("Id,Prediction\n1,0.5,unexpected\n", encoding="utf-8")

    with pytest.raises(ValueError, match="more values than columns"):
        validate_rows(str(submission), ["Id", "Prediction"])
