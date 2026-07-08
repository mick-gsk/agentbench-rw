"""Tests for CLI command handlers (regression coverage for output-path handling)."""

from __future__ import annotations

import re

import pytest

from agentbench.cli import main
from agentbench.scenarios.registry import get_registry


def _record_live_trace(tmp_path):
    """Record one live orchestrator trace and return its path."""
    live_dir = tmp_path / "live"
    rc = main(
        [
            "run",
            "--adapter",
            "orchestrator",
            "--scenario",
            "orchestrator_s1_solo_bugfix",
            "--mode",
            "live",
            "--output-dir",
            str(live_dir),
        ]
    )
    assert rc == 0
    return next(live_dir.glob("*.jsonl"))


class TestRunCommand:
    def test_replay_report_creates_missing_output_dir(self, tmp_path) -> None:
        """Regression: replay + --report crashed with FileNotFoundError when
        --output-dir did not exist (only the trace writer created it)."""
        trace = _record_live_trace(tmp_path)
        replay_dir = tmp_path / "does" / "not" / "exist"

        main(
            [
                "run",
                "--adapter",
                "orchestrator",
                "--scenario",
                "orchestrator_s1_solo_bugfix",
                "--mode",
                "replay",
                "--trace-file",
                str(trace),
                "--report",
                "--output-dir",
                str(replay_dir),
            ]
        )

        assert (replay_dir / "orchestrator_s1_solo_bugfix_report.md").exists()

    def test_help_example_is_registered_scenario(self, capsys) -> None:
        """Regression: --scenario help suggested 's1_solo_bugfix', which is not
        a registered scenario name (they are adapter-prefixed)."""
        with pytest.raises(SystemExit):
            main(["run", "--help"])
        help_text = capsys.readouterr().out
        match = re.search(r"e\.g\. ([a-z0-9_]+)", help_text)
        assert match, "run --help should include a scenario example"
        assert match.group(1) in get_registry(), (
            f"help example {match.group(1)!r} is not a registered scenario"
        )


class TestReportCommand:
    def test_output_accepts_directory(self, tmp_path) -> None:
        """Regression: --output <dir> crashed with IsADirectoryError."""
        trace = _record_live_trace(tmp_path)
        out_dir = tmp_path / "reports"
        out_dir.mkdir()

        rc = main(["report", "--trace", str(trace), "--output", str(out_dir)])

        assert rc == 0
        assert (out_dir / "orchestrator_s1_solo_bugfix_report.md").exists()

    def test_radar_output_directory_receives_both_files(self, tmp_path) -> None:
        """Regression: with --radar, --output's location was silently replaced
        by its parent directory."""
        trace = _record_live_trace(tmp_path)
        out_dir = tmp_path / "reports"
        out_dir.mkdir()

        rc = main(["report", "--trace", str(trace), "--output", str(out_dir), "--radar"])

        assert rc == 0
        assert (out_dir / "orchestrator_s1_solo_bugfix_report.md").exists()
        assert (out_dir / "orchestrator_s1_solo_bugfix_radar.svg").exists()
