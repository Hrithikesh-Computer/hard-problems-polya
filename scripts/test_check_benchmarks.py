from scripts.check_benchmarks import check_benchmark


def test_check_benchmark_accepts_current_mean(tmp_path) -> None:
    actual = tmp_path / "actual.json"
    baseline = tmp_path / "baseline.json"
    actual.write_text('{"mean": 0.05}', encoding="utf-8")
    baseline.write_text('{"maximum_mean_regression": 0.10}', encoding="utf-8")

    assert check_benchmark(str(actual), str(baseline))
