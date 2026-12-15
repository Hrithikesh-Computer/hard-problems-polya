from scripts.check_euler_policy import find_public_euler_content


def test_finds_public_solution_beyond_problem_100(tmp_path) -> None:
    folder = tmp_path / "project-euler" / "0252-convex-holes"
    folder.mkdir(parents=True)
    (folder / "solution.py").write_text("def answer():\n    return 42\n", encoding="utf-8")

    violations = find_public_euler_content(tmp_path)

    assert violations == [folder / "solution.py"]


def test_allows_problem_100_and_below(tmp_path) -> None:
    folder = tmp_path / "project-euler" / "0066-diophantine-equation"
    folder.mkdir(parents=True)
    (folder / "notes.md").write_text("# Public under #100\n", encoding="utf-8")

    assert find_public_euler_content(tmp_path) == []
