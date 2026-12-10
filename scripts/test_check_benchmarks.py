from scripts.check_benchmarks import check_benchmark


def test_check_benchmark_accepts_current_mean(tmp_path) -> None:
    actual = tmp_path / "actual.json"
    baseline = tmp_path / "baseline.json"
    actual.write_text(
        '{"mean": 0.05, "seed": 0, "command": "python scripts/run_experiment.py 0", '
        '"hardware": "test runner", "python": "3.12"}',
        encoding="utf-8",
    )
    baseline.write_text('{"maximum_mean_regression": 0.10}', encoding="utf-8")

    assert check_benchmark(str(actual), str(baseline))


def test_check_benchmark_rejects_missing_reproducibility_metadata(tmp_path) -> None:
    actual = tmp_path / "actual.json"
    baseline = tmp_path / "baseline.json"
    actual.write_text('{"mean": 0.05}', encoding="utf-8")
    baseline.write_text('{"maximum_mean_regression": 0.10}', encoding="utf-8")

    try:
        check_benchmark(str(actual), str(baseline))
    except RuntimeError as error:
        assert "benchmark metadata missing" in str(error)
    else:
        raise AssertionError("missing metadata should be rejected")
