"""Upgrade a standard Parslet installation through its original installer."""

import json
import os
import shutil
import subprocess
import sys
import sysconfig
from importlib import metadata
from pathlib import Path

PACKAGE = "parslet"


def update() -> int:
    """Upgrade the installed package without modifying a source checkout."""
    try:
        dist = metadata.distribution(PACKAGE)
        installed_cli = Path(dist.locate_file("parslet/main_cli.py")).resolve()
        running_cli = Path(__file__).with_name("main_cli.py").resolve()
        if running_cli != installed_cli or dist.read_text("direct_url.json"):
            print(
                "Source or direct install. Update it from its original source.",
                file=sys.stderr,
            )
            return 2
    except metadata.PackageNotFoundError:
        print(
            "No installed Parslet package found; update your checkout.", file=sys.stderr
        )
        return 2

    prefix = Path(sys.prefix)
    pipx_metadata = prefix / "pipx_metadata.json"
    env = None
    if pipx_metadata.is_file():
        try:
            package = json.loads(pipx_metadata.read_text(encoding="utf-8"))
            if package["main_package"]["package"] != PACKAGE:
                raise ValueError("Unexpected package in pipx metadata")
            if prefix.parent.name != "venvs" or prefix.name != PACKAGE:
                raise ValueError("Unexpected pipx environment layout")
        except (OSError, ValueError, TypeError, KeyError):
            print("Run the update with your original pipx command.", file=sys.stderr)
            return 2
        installer = shutil.which("pipx")
        if installer is None:
            print("pipx was not found. Run pipx upgrade parslet.", file=sys.stderr)
            return 2
        command = [installer, "upgrade", PACKAGE]
        env = {**os.environ, "PIPX_HOME": str(prefix.parent.parent)}
    elif dist.read_text("INSTALLER") and dist.read_text("INSTALLER").strip() == "pip":
        managed = Path(sysconfig.get_path("stdlib")) / "EXTERNALLY-MANAGED"
        if sys.prefix == sys.base_prefix and managed.is_file():
            print(
                "This Python is externally managed. Use its package manager.",
                file=sys.stderr,
            )
            return 2
        command = [sys.executable, "-m", "pip", "install", "--upgrade", PACKAGE]
    else:
        print("Update Parslet with the installer that installed it.", file=sys.stderr)
        return 2

    try:
        return subprocess.run(command, env=env, check=False).returncode
    except OSError as exc:
        print(f"Could not start the installer: {exc}", file=sys.stderr)
        return 1
