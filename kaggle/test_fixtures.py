from kaggle.fixtures import load_fixture, write_synthetic_fixtures


def test_synthetic_kaggle_fixtures_are_loadable(tmp_path) -> None:
    paths = write_synthetic_fixtures(tmp_path)

    assert len(load_fixture(paths["classification"])) == 40
    assert len(load_fixture(paths["forecasting"])) == 90
    assert len(load_fixture(paths["adversarial"])) == 60
