# Handover Plan: Rename Repository to `orcha`

This document is a step by step execution plan for renaming this repository
from `dev-orchestrator` to `orcha` (Orchestrator Agent). Follow the steps in
exact order. Do not skip verification commands and do not run blind global
search and replace across the repository.

## Target Names

| Item | Old value | New value |
| :--- | :--- | :--- |
| GitHub repository slug | `daveonche/dev-orchestrator` | `daveonche/orcha` |
| Git HTTPS URL | `https://github.com/daveonche/dev-orchestrator.git` | `https://github.com/daveonche/orcha.git` |
| Git SSH URL | `git@github.com:daveonche/dev-orchestrator.git` | `git@github.com:daveonche/orcha.git` |
| Raw GitHub URL prefix | `https://raw.githubusercontent.com/daveonche/dev-orchestrator/` | `https://raw.githubusercontent.com/daveonche/orcha/` |
| Product display name (first mention) | `Agentic AI Development-Workflow` or `AIAssistant` | `Orcha (Orchestrator Agent)` |
| Product display name (later mentions) | `Agentic AI Development-Workflow` or `AIAssistant` | `Orcha` |
| Clone directory name | `dev-orchestrator` | `orcha` |

## Strict Rules for the Executing Model

1. Never run a global find and replace across the repository.
2. Edit only the files explicitly listed in the current step.
3. Load every file you plan to edit with `/add` and every file you need to read with `/read-only` before drafting any edit.
4. Run the verification command at the end of every step. If a command fails, fix the failure before moving to the next step.
5. Make one small commit per completed step, or wait until the human asks to commit. Never leave broken tests behind.

## Do Not Rename (Protected Identifiers and Historical Files)

Do not change any of the items below. Renaming them breaks consumer
repositories, runtime tests, or historical records.

### Protected Technical Identifiers

- `.agent/` directory path
- `$agent-orchestrator` and `$workflow-orchestrator` shorthand commands
- `ai-assistant` git remote name in `scripts/install.sh` (existing consumer installs rely on this remote name)
- `AI_ASSISTANT_SESSION_ID` environment variable
- `TOOL_NAME = "ai-assistant"`, container name prefix `ai-assistant-`, log prefix `ai-assistant-`, and spinner text `Loading AI Assistant...` in `.agent/launcher.py`
- `ai-assistant` package and script name in `.agent/pyproject.toml`
- `ai-assistant:ci` Docker tag in `.github/workflows/ci.yml`
- `## AI Assistant Compatibility` headings in `SKILL.meta.md` files and pack standards
- `tests/test_commit_msg_hook.py` line 99 (`Merge pull request #12 from daveonche/gate`, which is a synthetic branch test fixture)
- `LICENSE` line 3 (`AI Assistant`): leave untouched unless the human explicitly asks to update it

### Protected Historical Files

Leave these files untouched as historical records of past sprints:

- `docs/analysis/*`
- `docs/dependencies/*`
- `docs/implementation_status.md`
- `docs/sprints/*`
- `docs/verification/*`

## Step 0: Pre-Flight Check

Before editing any file, confirm you are on `main`, the working tree is clean,
and the current test suite passes.

```bash
out=$(git --no-pager branch --show-current; git --no-pager status --porcelain); [ -n "$out" ] && printf '%s\n' "$out" || echo "EMPTY: no branch or status output"
```

```bash
bash -o pipefail -c "python3 -m pytest --exitfirst 2>&1 | tail -n 50"
```

Stop if the branch is not `main`, if uncommitted changes exist, or if pytest
fails.

## Step 1: Update `scripts/install.sh` and Installer Tests (Part 1)

Files to load with `/add`:
`scripts/install.sh tests/test_s2_1_step2.py tests/test_s2_1_step4.py tests/test_s6_3_step2.py tests/test_s6_4_step3.py`

### Changes in `scripts/install.sh`

1. Update header comment and usage display text from `Agentic AI Development-Workflow` to `Orcha (Orchestrator Agent)` (first mention) and `Orcha` (short repeats). Keep the `ai-assistant` remote identifier unchanged.
2. Change `DEFAULT_REPO_URL` to `https://github.com/daveonche/orcha.git`.
3. Keep legacy migration for `https://github.com/daveonche/ai_assistant.git` AND add `https://github.com/daveonche/dev-orchestrator.git` as a second legacy URL that update mode rewrites to `${REPO_URL}` (for example, using a `LEGACY_REPO_URLS` array or matching both `LEGACY_REPO_URL_V1` and `LEGACY_REPO_URL_V2`). Never remove support for `ai_assistant.git`.
4. Update the two `curl` usage examples (around lines 86 and 87) from `raw.githubusercontent.com/daveonche/dev-orchestrator/` to `raw.githubusercontent.com/daveonche/orcha/`. Do not change the pinned version tag (`v2.0.9` or current `DEFAULT_REF`).

### Changes in Installer Tests (Part 1)

1. `tests/test_s2_1_step2.py`: update the expected default URL assertion from `https://github.com/daveonche/dev-orchestrator.git` to `https://github.com/daveonche/orcha.git`.
2. `tests/test_s2_1_step4.py`: update the git `insteadOf` URL rewrite from `https://github.com/daveonche/dev-orchestrator.git` to `https://github.com/daveonche/orcha.git`.
3. `tests/test_s6_4_step3.py`: update the git `insteadOf` URL rewrite from `https://github.com/daveonche/dev-orchestrator.git` to `https://github.com/daveonche/orcha.git`.
4. `tests/test_s6_3_step2.py`: update the expected display title constant from `Agentic AI Development-Workflow` to `Orcha (Orchestrator Agent)` (matching `scripts/install.sh`) while keeping the assertion that the `ai-assistant` remote name is unchanged.

### Verify Step 1

```bash
bash -o pipefail -c "python3 -m pytest --exitfirst tests/test_s2_1_step1.py tests/test_s2_1_step2.py tests/test_s2_1_step4.py tests/test_s6_3_step2.py tests/test_s6_4_step3.py 2>&1 | tail -n 50"
```

## Step 2: Update Installer Update and Migration Tests

Files to load with `/add`: `tests/test_s2_1_step3.py`

### Changes in `tests/test_s2_1_step3.py`

1. Update every canonical expected URL and `insteadOf` rewrite from `https://github.com/daveonche/dev-orchestrator.git` to `https://github.com/daveonche/orcha.git`.
2. Keep the existing legacy migration tests that start with `https://github.com/daveonche/ai_assistant.git` and update their expected target URL to `https://github.com/daveonche/orcha.git`.
3. Add matching legacy migration tests confirming that an existing `ai-assistant` remote pointing at `https://github.com/daveonche/dev-orchestrator.git` is migrated to `https://github.com/daveonche/orcha.git` (both in the stubbed remote test and the real git update test).

### Verify Step 2

```bash
bash -o pipefail -c "python3 -m pytest --exitfirst tests/test_s2_1_step3.py 2>&1 | tail -n 50"
```

## Step 3: Update `scripts/release.sh`, `README.md`, and `tests/test_s2_1_step5.py` Together

Update these three files in the same step because
`tests/test_release_ref_consistency.py` checks `scripts/install.sh`,
`README.md`, and `tests/test_s2_1_step5.py` together.

Files to load with `/read-only`: `tests/test_release_ref_consistency.py tests/test_release_script.py`
Files to load with `/add`: `scripts/release.sh README.md tests/test_s2_1_step5.py`

### Changes in `scripts/release.sh`

1. Line 2 comment: replace `AIAssistant` with `Orcha (Orchestrator Agent)`.
2. Line 19: change `DEFAULT_REPO_URL` to `https://github.com/daveonche/orcha.git`.
3. Line 21: change `RAW_URL_REPO` from `dev-orchestrator` to `orcha`.
4. Line 49 usage text: replace `AIAssistant` with `Orcha`.

### Changes in `README.md`

1. Update the H1 heading to `# Orcha (Orchestrator Agent)` and update the opening description to use `Orcha (Orchestrator Agent)` on first mention and `Orcha` thereafter.
2. Replace `https://github.com/daveonche/dev-orchestrator.git` with `https://github.com/daveonche/orcha.git` and `cd dev-orchestrator` with `cd orcha`.
3. Replace all `https://raw.githubusercontent.com/daveonche/dev-orchestrator/` URLs with `https://raw.githubusercontent.com/daveonche/orcha/`. Do not alter the pinned version tag.
4. Keep the `ai-assistant` remote name, `ai-assistant` CLI command, and `ai-assistant-*.log` log filename descriptions unchanged.

### Changes in `tests/test_s2_1_step5.py`

1. Update `INSTALL_COMMAND` from `https://raw.githubusercontent.com/daveonche/dev-orchestrator/` to `https://raw.githubusercontent.com/daveonche/orcha/`. Keep the pinned version tag unchanged.

### Verify Step 3

```bash
bash -o pipefail -c "python3 -m pytest --exitfirst tests/test_s2_1_step5.py tests/test_release_ref_consistency.py tests/test_release_script.py 2>&1 | tail -n 50"
```

## Step 4: Extend the Repo-Wide Rename Guard Test

Files to load with `/add`: `tests/test_s6_3_step4.py`

### Changes in `tests/test_s6_3_step4.py`

1. Keep the existing checks forbidding `github.com/daveonche/ai_assistant` and `ai_assistant`.
2. Add a check forbidding `dev-orchestrator` across tracked non-doc files.
3. Update `ALLOWED_MATCHES` so the exact intentional legacy migration lines for both `https://github.com/daveonche/ai_assistant.git` and `https://github.com/daveonche/dev-orchestrator.git` in `scripts/install.sh` and `tests/test_s2_1_step3.py` are explicitly allowlisted, while any other occurrence fails the test.
4. Remove the dead `:(exclude)tests/test_s7_2_step1.py` entry from `EXCLUDED_PATHS` (that test file no longer exists).

### Verify Step 4

```bash
bash -o pipefail -c "python3 -m pytest --exitfirst tests/test_s6_3_step4.py 2>&1 | tail -n 50"
```

## Step 5: Update Agent Context and Living Documentation

Files to load with `/read-only`: `.agent/specs/references/github-flavored-markdown.md .agent/specs/AFM.md`
Files to load with `/add`: `AGENTS.md .agent/AGENTS.md docs/requirements/core_requirements.md docs/vision/project_vision.md docs/tech_stack.md docs/architecture/architecture.md docs/architecture/diagrams/architecture-overview.mmd`

### Changes

1. `AGENTS.md`: update H1 from `# Dev Orchestrator Agent Context` to `# Orcha (Orchestrator Agent) Context`, and update the intro sentence to use `Orcha (Orchestrator Agent)`.
2. `.agent/AGENTS.md`: introduce the product as `Orcha (Orchestrator Agent)` in the opening paragraph while keeping the H1, section headings, `$agent-orchestrator`, and `$workflow-orchestrator` unchanged so no prompt contract test breaks.
3. `docs/requirements/core_requirements.md`: replace `AIAssistant` in the H1 heading with `Orcha (Orchestrator Agent)`.
4. `docs/vision/project_vision.md`: replace the four `AIAssistant` references with `Orcha (Orchestrator Agent)` on first mention and `Orcha` on later mentions.
5. `docs/tech_stack.md` and `docs/architecture/architecture.md`: check for any `dev-orchestrator`, `AIAssistant`, or `Agentic AI Development-Workflow` mentions and update them to `Orcha (Orchestrator Agent)` / `Orcha`.
6. `docs/architecture/diagrams/architecture-overview.mmd`: update the stale `.agent/ai_assistant.py` node label on line 3 to `.agent/launcher.py` (note to the human that `architecture-overview.png` should be re-rendered if kept in sync).

### Verify Step 5

```bash
bash -o pipefail -c "python3 -m pytest --exitfirst tests/test_s1_4_step4.py tests/test_s1_7_step3.py tests/test_s1_7_step4.py tests/test_s4_2_step2.py tests/test_s4_2_step3.py 2>&1 | tail -n 50"
```

## Step 6: Full Verification Gate

Run the entire test suite and check for any stray references in live files.

```bash
bash -o pipefail -c "python3 -m pytest --exitfirst 2>&1 | tail -n 50"
```

```bash
out=$(git --no-pager grep -inE 'dev[-_ ]?orchestrator|ai_assistant|AIAssistant|Agentic AI Development-Workflow' -- . ':(exclude)docs/analysis' ':(exclude)docs/dependencies' ':(exclude)docs/implementation_status.md' ':(exclude)docs/plans' ':(exclude)docs/sprints' ':(exclude)docs/verification'); [ -n "$out" ] && printf '%s\n' "$out" || echo "EMPTY: no stray old name references in live files"
```

Expected result of the grep check: only the intentional legacy URL migration
lines in `scripts/install.sh`, `tests/test_s2_1_step3.py`, and
`tests/test_s6_3_step4.py` (and the `OLD_TITLE` assertion in
`tests/test_s6_3_step2.py`). Fix any other match before committing.

Commit all rename changes and push to the current remote before Step 7.

## Step 7: Human-Only GitHub Rename, Remote Update, and Release

The executing model must stop after Step 6 is committed and pushed, then hand
these final actions to the human:

1. In GitHub repository Settings for `daveonche/dev-orchestrator`, rename the repository to `orcha`. Do not create a new repo named `dev-orchestrator` so GitHub keeps redirecting old links.
2. Update the local `origin` remote URL and verify connectivity:

```bash
git --no-pager remote set-url origin git@github.com:daveonche/orcha.git && git --no-pager ls-remote origin HEAD && echo OK || echo FAILED
```

3. Cut a new release (for example, type `release auto` in chat) so the new tag and `https://raw.githubusercontent.com/daveonche/orcha/<tag>/scripts/install.sh` go live and consumer projects can update cleanly.
