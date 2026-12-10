import subprocess
import sys

from scripts import check_repo
from test_support import load_module


def test_main_returns_timeout_status(monkeypatch, capsys) -> None:
    monkeypatch.setattr(check_repo, "COMMANDS", (("slow-check", [sys.executable]),))

    def timeout(command: list[str], check: bool, timeout: int) -> subprocess.CompletedProcess:
        assert command == [sys.executable]
        assert check is False
        assert timeout == check_repo.COMMAND_TIMEOUT_SECONDS
        raise subprocess.TimeoutExpired(command, timeout)

    monkeypatch.setattr(check_repo.subprocess, "run", timeout)

    assert check_repo.main() == 124
    assert "slow-check timed out after 300 seconds" in capsys.readouterr().err


def test_load_module_accepts_windows_separators_on_any_platform() -> None:
    module = load_module(
        "cross_platform_test_module",
        r"control\pid-pendulum-mini-project\solution.py",
    )

    assert callable(module.pid_control)
