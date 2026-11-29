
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

## Release commands

When the user types `release auto` or `release <version>` in chat, run the
release script in the log-redirect form — it runs the pytest suite twice
(clean-tree preflight and post-bump validation) and would flood the context
bare:

- `release auto`:
  `mkdir -p .log && ./scripts/release.sh --auto > .log/release.log 2>&1 && echo OK || { echo FAILED; grep -nE "error|FAILED|ERROR" .log/release.log | tail -n 20; }`
- `release <version>`:
  `mkdir -p .log && ./scripts/release.sh <version> > .log/release.log 2>&1 && echo OK || { echo FAILED; grep -nE "error|FAILED|ERROR" .log/release.log | tail -n 20; }`

`<version>` is the v-prefixed tag to cut; add the prefix when the user types a
bare number (`release 2.0.3` runs `./scripts/release.sh v2.0.3`), per the
script's own validation. `--auto` instead increments the current pinned
reference's patch segment. The script enforces its prerequisites itself
(branch main, clean tree, in sync with origin/main, tag unused) and dies with
an `error:` line into the log when they fail — report the failure tail, never
retry blindly. OK means the bump was committed, tagged, and pushed to origin.
