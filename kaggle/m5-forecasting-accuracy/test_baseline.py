import pytest

from test_support import load_module

m5 = load_module("m5_baseline", "kaggle/m5-forecasting-accuracy/baseline.py")


def test_seasonal_naive_repeats_last_season_for_each_series() -> None:
    assert m5.seasonal_naive([[1, 2, 3], [4, 5, 6]], horizon=5, season_length=2) == [
        [2.0, 3.0, 2.0, 3.0, 2.0],
        [5.0, 6.0, 5.0, 6.0, 5.0],
    ]


def test_seasonal_naive_handles_short_and_empty_histories() -> None:
    assert m5.seasonal_naive([[7], []], horizon=3, season_length=7) == [[7.0] * 3, [0.0] * 3]


@pytest.mark.parametrize(("horizon", "season_length"), [(0, 7), (1, 0)])
def test_seasonal_naive_rejects_non_positive_windows(horizon: int, season_length: int) -> None:
    with pytest.raises(ValueError):
        m5.seasonal_naive([[1]], horizon=horizon, season_length=season_length)
