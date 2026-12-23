import os
import subprocess
import sys
from pathlib import Path

import pytest

WORKFLOW = Path(__file__).resolve().parents[1] / "use_cases" / "website_handover.py"
FAKE_VALUE = "DO_NOT_PRINT_SAMPLE_VALUE"


@pytest.mark.parametrize(
    ("tool_body", "expected"),
    [
        (None, "TTK is not installed or not on PATH."),
        (
            """printf '%s\\n' '{"schema_version":1,"status":"ok","missing_keys":[]}'""",
            "All expected environment settings are present.",
        ),
        (
            """printf '%s\\n' '{"schema_version":1,"status":"missing","missing_keys":["API_URL"]}'
exit 1""",
            "Missing environment settings: API_URL",
        ),
        (
            f"echo {FAKE_VALUE} >&2; exit 2",
            "TTK could not complete the check.",
        ),
        (
            f"""echo '{{"schema_version":1,"status":"missing","missing_keys":["{FAKE_VALUE}=secret"]}}'
exit 1""",
            "TTK did not return a supported JSON report.",
        ),
    ],
)
def test_handover_cli(tmp_path: Path, tool_body: str | None, expected: str) -> None:
    project = tmp_path / "website with spaces"
    project.mkdir()
    if tool_body is not None:
        ttk = tmp_path / "ttk"
        ttk.write_text(
            "#!/bin/sh\n"
            '[ "$#" = 4 ] && [ "$1" = run ] && [ "$2" = site-env-check ] && '
            '[ "$3" = "$PARSLET_HANDOVER_PROJECT" ] && [ "$4" = --json ] || exit 3\n'
            f"{tool_body}\n"
        )
        ttk.chmod(0o755)

    outcome = subprocess.run(
        [sys.executable, "-m", "parslet.main_cli", "run", str(WORKFLOW), "--offline"],
        env={**os.environ, "PATH": str(tmp_path), "PARSLET_HANDOVER_PROJECT": str(project)},
        capture_output=True,
        text=True,
        timeout=25,
        check=True,
    )
    assert expected in outcome.stdout
    assert FAKE_VALUE not in outcome.stdout + outcome.stderr
