from scripts.check_public_docs import missing_public_docstrings


def test_public_docstring_check(tmp_path) -> None:
    source = tmp_path / "module.py"
    source.write_text("def undocumented():\n    return 1\n", encoding="utf-8")

    assert missing_public_docstrings(str(tmp_path)) == [f"{source}:1:undocumented"]
