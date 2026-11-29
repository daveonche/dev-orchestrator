
Agent context for this repository: the Agent Workflow & Context Orchestrator —
aider runs in docker here, and the `.agent/` folder is installed into consumer
projects for orchestration.

## Build and test commands

- Run tests: `bash -o pipefail -c "python3 -m pytest --exitfirst 2>&1 | tail -n 50"`

Each element of the command is mandatory:

- `bash -o pipefail -c` — the login shell may be dash; this wrapper guarantees
  bash, and pipefail preserves the test suite's exit code through the tail so
  CI and command runners see the real result.
- `--exitfirst` — pytest's own stop-early option (`python3 -m pytest --help`:
  "Exit instantly on first error or failed test"); halts at the first failing
  test instead of dumping every failure of a large suite.
- `2>&1` — merges stderr (dependency-manager noise prints there) into the same
  stream.
- `| tail -n 50` — bounds the output while always retaining the tail, where
  the result block prints (pytest's summary line or the failure summary).

## Testing instructions

- Run the test command and fix failures before finishing a change.
