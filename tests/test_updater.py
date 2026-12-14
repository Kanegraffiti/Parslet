"""The updater uses only the original installation channel."""

import json
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

from pytest import MonkeyPatch

from parslet import updater


def fake_distribution(monkeypatch: MonkeyPatch, direct_url: str | None = None) -> Mock:
    dist = Mock()
    dist.locate_file.return_value = updater.Path(updater.__file__).with_name(
        "main_cli.py"
    )
    dist.read_text.side_effect = lambda key: {
        "INSTALLER": "pip\n",
        "direct_url.json": direct_url,
    }.get(key)
    monkeypatch.setattr(updater.metadata, "distribution", lambda name: dist)
    run = Mock(return_value=SimpleNamespace(returncode=0))
    monkeypatch.setattr(updater.subprocess, "run", run)
    return run


def test_pip_update_uses_current_interpreter(
    monkeypatch: MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setattr(sys, "prefix", str(tmp_path))
    run = fake_distribution(monkeypatch)
    assert updater.update() == 0
    run.assert_called_once_with(
        [sys.executable, "-m", "pip", "install", "--upgrade", "parslet"],
        env=None,
        check=False,
    )


def test_direct_install_is_not_changed(monkeypatch: MonkeyPatch) -> None:
    run = fake_distribution(monkeypatch, direct_url='{"dir_info":{"editable":true}}')
    assert updater.update() == 2
    run.assert_not_called()


def test_pipx_update_uses_original_home(
    monkeypatch: MonkeyPatch, tmp_path: Path
) -> None:
    prefix = tmp_path / "venvs" / "parslet"
    prefix.mkdir(parents=True)
    (prefix / "pipx_metadata.json").write_text(
        json.dumps({"main_package": {"package": "parslet"}}), encoding="utf-8"
    )
    monkeypatch.setattr(sys, "prefix", str(prefix))
    monkeypatch.setattr(updater.shutil, "which", lambda _: "/fake/pipx")
    run = fake_distribution(monkeypatch)
    assert updater.update() == 0
    assert run.call_args.args[0] == ["/fake/pipx", "upgrade", "parslet"]
    assert run.call_args.kwargs["env"]["PIPX_HOME"] == str(tmp_path)


def test_externally_managed_install_is_not_changed(
    monkeypatch: MonkeyPatch, tmp_path: Path
) -> None:
    (tmp_path / "EXTERNALLY-MANAGED").touch()
    monkeypatch.setattr(sys, "prefix", str(tmp_path))
    monkeypatch.setattr(sys, "base_prefix", str(tmp_path))
    monkeypatch.setattr(updater.sysconfig, "get_path", lambda _: str(tmp_path))
    run = fake_distribution(monkeypatch)
    assert updater.update() == 2
    run.assert_not_called()
