# Sprint 7 Stories

## Story S7.1: Testing Tooling Pre-Provisioning

- Status: Completed 2026-11-21

As a developer, I want the testing skills' runners and browser tooling pre-provisioned in the assistant image so that consumer projects get readily available testing tooling like the pentest toolkit already does.

Scope: backend

Acceptance Criteria:

- The pre-provisioning scope decision is made and recorded (e.g., Playwright reusing the baked system Chromium for `$testing-component-test`/`$testing-e2e-test`; per-project packages stay with `$code-dependency-management`)
- The chosen tooling is baked/pre-staged in `.agent/Dockerfile.aider`, reusing the existing Node.js 22.x (Layer C) and Chromium (Layer A) — no new base image
- The pins are recorded in `docs/tech_stack.md` (new section following the "Pentest Toolkit Pins" pattern, with pin nature per component)
- The audit suites are extended (e.g., a `tests/test_audit_*` suite following `tests/test_audit_pentest_toolkit.py` / `tests/test_audit_dockerfile_supply_chain.py`)
- The full verification suite stays green

Dependencies: None

Developer Notes:

- Implements the post-Sprint-6 user-introduced requirement (testing tooling availability); no existing REQ covers it — same pattern as S6.3's rename
- Dockerfile edits require the docker conventions reference (routing table); `docs/tech_stack.md` edits require the GFM conventions reference
- Scope boundary from the status report: per-project packages are detected from the consumer's dependency definition file and routed through `$code-dependency-management` — only the shared runners/browser tooling are pre-provisioned
- pytest 8.3.5 (Layer D3) stays scoped to this repository's own suite unless the scope decision says otherwise

## Story S7.2: Documentation Drift Sweep (S6.1/S6.3 Renames)

- Status: Completed 2026-11-21

As a developer, I want the remaining pre-rename references corrected so that the recorded pins and requirements match shipped behavior.

Scope: backend

Acceptance Criteria:

- `docs/tech_stack.md` references `.agent/launcher.py` in Launch Runtime, Version Lock Rationale, and Verified Host Runtime Pin; no `.agent/ai_assistant.py` references remain in that file
- `docs/requirements/core_requirements.md` REQ-5 is aligned with `./.agent/start.sh`; the removed root `agent.sh` is no longer referenced
- `tests/test_release_ref_consistency.py` stays green

Dependencies: None

Developer Notes:

- Small and independent of S7.1; both stories touch `docs/tech_stack.md` but the edits do not overlap (S7.1 adds pin sections, S7.2 corrects module paths)
- Maps to REQ-3/REQ-5 wording alignment; the drift evidence is recorded in the status report (the `.agent/start.sh` exec line proves the module path)
- GFM conventions reference required for both files (routing table)

## Story S7.3: Sprint 7 Record Documentation

- Status: Completed 2026-11-21

As a developer, I want the Sprint 7 work recorded in the project docs, so that the sprint history and implementation status reflect the testing-tooling and documentation-drift work.

Scope: backend

Acceptance Criteria:

- `docs/implementation_status.md` gains a Sprint 7 section listing the S7.1–S7.2 work as completed steps, and its Priority Order section is updated to reflect the new backlog state
- Documentation passes the markdown conventions

Dependencies: S7.1, S7.2

Developer Notes:

- Follows the S4.4/S5.2/S6.6 record-keeping pattern
- Documentation-only; load the GFM conventions reference before editing (routing table)

## Sprint Technical Rationale

These stories follow the minimal dependency chain of the approved Priority Order: S7.1 directly implements the new testing-tooling requirement by pre-provisioning the runners in the image, S7.2 independently corrects the remaining rename drift so recorded pins stay truthful, and S7.3 records the sprint per the established record-keeping pattern. No UI or mobile scope exists in this sprint, so the conditional Frontend Design / Mobile App Design phases do not trigger.
