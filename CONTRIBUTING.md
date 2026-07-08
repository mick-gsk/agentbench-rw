# Contributing to AgentBench-RW

Thanks for your interest in improving AgentBench-RW! This document covers the
development setup, quality gates, and the two most common extension points.

## Development setup

```bash
git clone https://github.com/mick-gsk/agentbench-rw.git
cd agentbench-rw

# With uv (recommended)
uv sync --extra dev
uv run pytest -q

# Or with pip
pip install -e ".[dev]"
pytest -q
```

Python 3.11+ is required. The core has a single runtime dependency (`jinja2`);
keep it that way — new runtime dependencies need a strong justification.

## Quality gates

Every change must pass the same checks CI runs:

```bash
ruff check .                # lint
ruff format --check .       # formatting
pytest tests/ --timeout=120 --cov=agentbench --cov-fail-under=80
python scripts/generate_baselines.py   # baselines must regenerate cleanly
```

Conventions:

- **Test-first for bug fixes** — write a failing regression test, watch it fail,
  then fix. Every fix in [CHANGELOG.md](CHANGELOG.md) 0.2.1 has one.
- **Determinism is a feature.** Trace replay must produce identical scores across
  runs and platforms. Nothing in the scoring path may depend on wall-clock time,
  randomness, or dict ordering.
- Commit format: `<type>(<module>): <description>` (`fix(traces): …`, `feat(adapters): …`).

## Adding a target adapter

An adapter connects AgentBench-RW to an agent framework. Implement the
`TargetAdapter` protocol from `agentbench/types.py`:

1. Create `agentbench/adapters/<name>/adapter.py` implementing `setup_scenario()`,
   `execute_turn()`, and `teardown()`.
2. Add at least three scenarios under `agentbench/adapters/<name>/scenarios/`
   (one per security zone 🟢/🟡/🔴), each subclassing `BaseScenario` with a
   `verify()` that checks the trace against ground truth.
3. Register the adapter in `agentbench/cli.py` (`_make_adapter`) and the scenarios
   via the registry.
4. Record baselines: `python scripts/generate_baselines.py`, then check the
   leaderboard picks them up: `agentbench leaderboard --traces-dir results/baseline`.

Existing adapters are the best reference — `orchestrator/` is the most complete,
`tau2bench/` shows a replay-only integration.

## Adding a scenario

Scenarios live next to their adapter. A scenario defines the action sequence,
the security zone, expected files/tools, and its `verify()` ground truth. Keep
`verify()` strict: it is what makes leaderboard pass rates meaningful.

## Reporting bugs

Open an issue with the command you ran, the full traceback, and — if the bug
involves scoring or replay — the trace file (`.jsonl`) that reproduces it.
Traces are self-contained, so attaching one usually makes the bug trivially
reproducible.
