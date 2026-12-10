import pytest

from test_support import load_module

math_baseline = load_module("aimo_baseline", "kaggle/kaggle-ai-math-olympiad/baseline.py")


def test_candidate_aggregation_and_verifier() -> None:
    assert math_baseline.majority_answer(["17", "12", "17"]) == "17"
    assert math_baseline.majority_answer(["A", "B"]) == "A"
    assert math_baseline.verified_answer(["unverified", "verified"], lambda value: value == "verified") == "verified"
    assert math_baseline.verified_answer(["unverified"], lambda _: False) is None


def test_candidate_helpers_handle_empty_inputs() -> None:
    assert math_baseline.answer_confidence([]) == {}
    with pytest.raises(ValueError):
        math_baseline.majority_answer([])
