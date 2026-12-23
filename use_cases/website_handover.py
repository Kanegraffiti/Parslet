"""Check a website's environment key names with the local Termux Toolkit."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from typing import NamedTuple

from parslet import ParsletFuture, parslet_task


class EnvCheck(NamedTuple):
    status: str
    missing_keys: tuple[str, ...] = ()


@parslet_task(allow_shell=True)
def check_environment(project: str) -> EnvCheck:
    """Run the fixed TTK command and accept only its v1 report."""
    try:
        directory = Path(project).resolve()
        if not project or not directory.is_dir():
            return EnvCheck("invalid_project")
    except (OSError, RuntimeError):
        return EnvCheck("invalid_project")
    ttk = shutil.which("ttk")
    if ttk is None:
        return EnvCheck("tool_unavailable")

    try:
        result = subprocess.run(
            [os.path.abspath(ttk), "run", "site-env-check", str(directory), "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=15,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return EnvCheck("check_failed")

    # Never forward raw child output, including errors from an older TTK.
    if result.returncode not in (0, 1):
        return EnvCheck("check_failed")
    try:
        report = json.loads(result.stdout)
    except ValueError:
        return EnvCheck("invalid_report")

    if not isinstance(report, dict) or type(report.get("schema_version")) is not int:
        return EnvCheck("invalid_report")
    keys = report.get("missing_keys")
    if (
        report["schema_version"] != 1
        or not isinstance(keys, list)
        or any(
            not isinstance(key, str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key)
            for key in keys
        )
    ):
        return EnvCheck("invalid_report")
    expected = "missing" if result.returncode else "ok"
    if report.get("status") != expected or bool(keys) != bool(result.returncode):
        return EnvCheck("invalid_report")
    return EnvCheck(expected, tuple(sorted(set(keys))))


@parslet_task
def show_report(result: EnvCheck) -> None:
    if result.status == "missing":
        print("Missing environment settings: " + ", ".join(result.missing_keys))
        return
    messages = {
        "ok": "All expected environment settings are present.",
        "invalid_project": "Set PARSLET_HANDOVER_PROJECT to an existing project folder.",
        "tool_unavailable": "TTK is not installed or not on PATH.",
        "check_failed": "TTK could not complete the check. Check the project and your TTK version.",
        "invalid_report": "TTK did not return a supported JSON report. Check your TTK version.",
    }
    print(messages[result.status])


def main() -> list[ParsletFuture]:
    project = os.environ.get("PARSLET_HANDOVER_PROJECT", "")
    return [show_report(check_environment(project))]
