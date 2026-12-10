import sys
from io import BytesIO
from types import SimpleNamespace

from test_support import load_module

module = load_module("arc161", "atcoder/arc161-d-equilibrium/solution.py")


def test_arc161_construction() -> None:
    for n in range(1, 31):
        for d in range(1, 15):
            edges = module.construct(n, d)
            possible = d <= (n - 1) // 2
            assert (edges is not None) == possible, (n, d, edges)
            if edges is not None:
                assert len(edges) == d * n
                assert len(set(edges)) == len(edges)
                assert all(1 <= u <= n and 1 <= v <= n and u != v for u, v in edges)


def test_arc161_cli_reports_possible_and_impossible_cases(monkeypatch, capsys) -> None:
    monkeypatch.setattr(sys, "stdin", SimpleNamespace(buffer=BytesIO(b"4 1")))
    module.main()
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "Yes"
    assert len(lines) == 5
    assert len({tuple(map(int, line.split())) for line in lines[1:]}) == 4

    monkeypatch.setattr(sys, "stdin", SimpleNamespace(buffer=BytesIO(b"3 2")))
    module.main()
    assert capsys.readouterr().out == "No\n"
