# Templates: Codebase Health Check

## Tool availability in the aider container

| Category | Tool | In container |
| :--- | :--- | :--- |
| Tests | `pytest` | Yes |
| Shell lint | `shellcheck` | Yes |
| Workflow lint | `actionlint` | Yes |
| Security scan | `semgrep`, `bandit` | Yes |
| Type check | `tsc` | No |
| Lint | `biome`, `eslint`, `ruff` | No |
| Dead code | `knip` | No |

## Root AGENTS.md config template

Add or update this section in the project root `AGENTS.md` after the user approves the detected commands:

```markdown
## Health Stack

- typecheck: <command or none>
- lint: <command or none>
- test: <command or none>
- deadcode: <command or none>
- shell: <command or none>
```

## Tool capture pattern

Run each tool through the log redirect pattern from `.agent/AGENTS.md`, keeping the full output in `.log/` and showing only the status line and the failure tail.
