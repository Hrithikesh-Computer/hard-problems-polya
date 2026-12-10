from scripts.check_benchmarks import check_benchmark


def test_check_benchmark_accepts_current_mean(tmp_path) -> None:
    actual = tmp_path / "actual.json"
    baseline = tmp_path / "baseline.json"
    actual.write_text(
        '{"mean": 0.05, "accuracy": 0.95, "seed": 0, "command": "python scripts/run_experiment.py 0", '
        '"hardware": "test runner", "python": "3.12"}',
        encoding="utf-8",
    )
    baseline.write_text('{"mean": 0.0, "maximum_mean_regression": 0.10, "minimum_accuracy": 0.9}', encoding="utf-8")

    assert check_benchmark(str(actual), str(baseline))


def test_check_benchmark_rejects_missing_reproducibility_metadata(tmp_path) -> None:
    actual = tmp_path / "actual.json"
    baseline = tmp_path / "baseline.json"
    actual.write_text('{"mean": 0.05}', encoding="utf-8")
    baseline.write_text('{"mean": 0.0, "maximum_mean_regression": 0.10, "minimum_accuracy": 0.9}', encoding="utf-8")

    try:
        check_benchmark(str(actual), str(baseline))
    except RuntimeError as error:
        assert "benchmark metadata missing" in str(error)
    else:
        raise AssertionError("missing metadata should be rejected")


def test_check_benchmark_rejects_missing_metric(tmp_path) -> None:
    actual = tmp_path / "actual.json"
    baseline = tmp_path / "baseline.json"
    actual.write_text(
        '{"seed": 0, "command": "run", "hardware": "test", "python": "3.12"}',
        encoding="utf-8",
    )
    baseline.write_text('{"mean": 0.0, "maximum_mean_regression": 0.1, "minimum_accuracy": 0.9}', encoding="utf-8")

    try:
        check_benchmark(str(actual), str(baseline))
    except RuntimeError as error:
        assert "metric missing" in str(error)
    else:
        raise AssertionError("missing metric should be rejected")


def test_check_benchmark_rejects_missing_file_and_non_finite_metric(tmp_path) -> None:
    actual = tmp_path / "actual.json"
    baseline = tmp_path / "baseline.json"
    baseline.write_text('{"mean": 0.0, "maximum_mean_regression": 0.1, "minimum_accuracy": 0.9}', encoding="utf-8")

    try:
        check_benchmark(str(actual), str(baseline))
    except FileNotFoundError:
        pass
    else:
        raise AssertionError("missing benchmark file should be rejected")

    actual.write_text(
        '{"mean": NaN, "accuracy": 0.95, "seed": 0, "command": "run", "hardware": "test", "python": "3.12"}',
        encoding="utf-8",
    )
    try:
        check_benchmark(str(actual), str(baseline))
    except RuntimeError as error:
        assert "finite" in str(error)
    else:
        raise AssertionError("non-finite metric should be rejected")


def test_check_benchmark_enforces_accuracy_floor(tmp_path) -> None:
    actual = tmp_path / "actual.json"
    baseline = tmp_path / "baseline.json"
    actual.write_text(
        '{"mean": 0.2, "accuracy": 0.8, "seed": 0, "command": "run", "hardware": "test", "python": "3.12"}',
        encoding="utf-8",
    )
    baseline.write_text('{"mean": 0.0, "maximum_mean_regression": 0.3, "minimum_accuracy": 0.9}', encoding="utf-8")

    try:
        check_benchmark(str(actual), str(baseline))
    except RuntimeError as error:
        assert "below minimum" in str(error)
    else:
        raise AssertionError("accuracy below baseline should be rejected")


def test_check_benchmark_enforces_regression_relative_to_baseline(tmp_path) -> None:
    actual = tmp_path / "actual.json"
    baseline = tmp_path / "baseline.json"
    actual.write_text(
        '{"mean": 0.25, "accuracy": 0.95, "seed": 0, "command": "run", "hardware": "test", "python": "3.12"}',
        encoding="utf-8",
    )
    baseline.write_text('{"mean": 0.05, "maximum_mean_regression": 0.1, "minimum_accuracy": 0.9}', encoding="utf-8")

    try:
        check_benchmark(str(actual), str(baseline))
    except RuntimeError as error:
        assert "mean regression" in str(error)
    else:
        raise AssertionError("regression relative to the baseline should be rejected")
