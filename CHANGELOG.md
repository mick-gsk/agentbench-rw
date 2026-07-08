# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.1] — 2026-07-08

### Fixed

- **Trace deserialization dropped `tool_calls`** — `jsonl_to_trace()` rebuilt events but
  silently discarded tool calls, so every replayed trace failed tool-based verification
  checks (`qc_run`, `correct_tool`). This zeroed the leaderboard pass rate for adapters
  whose scenarios verify tool usage, even though the recorded JSONL contained the calls.
- **Leaderboard heatmap always showed 0% for Cost and Safety** — the heatmap looked up
  dimensions named `cost`/`safety` while the scorer emits `cost_efficiency`/`safety_compliance`.
- **`run --mode replay --report` crashed** with `FileNotFoundError` when `--output-dir`
  did not exist (only the live-mode trace writer created it).
- **`report --output <dir>` crashed** with `IsADirectoryError`; a directory now receives
  `<scenario>_report.md`, and with `--radar` both files land in that directory instead of
  silently being redirected to its parent.
- `run --scenario` help text suggested `s1_solo_bugfix`, which is not a registered
  scenario name — scenario names are adapter-prefixed (`orchestrator_s1_solo_bugfix`).

### Changed

- Baseline traces consolidated to one canonical trace per (adapter, scenario) pair,
  re-recorded with the fixed serializer — 12 traces instead of 118 accumulated duplicates.
- `results/COMPARISON.md` is generated in English and covers all 12 baseline traces.
- Project URLs point to the current repository owner; `Changelog` URL points to this file.
- `pytest-timeout` added to the dev extras (CI already passed `--timeout=120`).

### Added

- Regression tests for all of the above (`tests/test_cli.py` plus serializer and
  leaderboard cases) — the suite grows from 278 to 284 tests.
- This changelog.

## [0.2.0] — 2026-03-18

### Added

- **TAU2-Bench adapter** (replay-only) with trace converter — 4th target adapter.
- **Cross-adapter leaderboard** (`agentbench leaderboard`) with rankings, per-scenario
  breakdown, dimension heatmap, and containment summary.
- Baseline traces for all 12 scenarios and a PyPI publish workflow (Trusted Publishing).
- Property-based tests (Hypothesis) fuzzing scoring, traces, and containment invariants.
- ADR-001: structured regex safety detection (replaces naive string matching).

## [0.1.0] — 2026-03-18

### Added

- Initial release: 7-dimension composite scoring with safety hard gate, dual-mode
  runner (live + deterministic trace replay), JSONL trace format, 20-code failure
  taxonomy, escalation policies v0/v1/v2 with grid-search optimizer, SVG radar
  reports, and three adapters (Task Orchestrator, LangGraph, AutoGen) with nine
  scenarios across three security zones.

[0.2.1]: https://github.com/mick-gsk/agentbench-rw/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/mick-gsk/agentbench-rw/releases/tag/v0.2.0
[0.1.0]: https://github.com/mick-gsk/agentbench-rw/commits/main
