# Chain Integration Batch Plan (temporary handover)

This file is a temporary execution plan for the remaining chain integration
work, written so a fresh session can apply the batch after this session is
cleared. Part 5 removes it with `git rm` once every edit is applied and
committed.

## State at handover

Applied and verified in the handing-off session (S1.7 suite 6 passed, full
suite 344 passed), committed in this handover's first commit:

- `.agent/AGENTS.md`: the CI/CD routing row activating `$ci-pipeline`.
- `.agent/workflows/ci/pipeline/SKILL.meta.md`: sync notes reworded to the
  routing classification, Version 1.0.2.
- `.agent/workflows/phases/project-scaffolding-chain/SKILL.md`: command list,
  Gotchas, Available Phase Commands table, and Workflow diagram extended
  with the nine conditional phases (2A, 3A, 4D, 9 through 14).

Committed earlier: 3d3e6ef (identity sentence), d1a8f96 (Next fallback).

## The approved classification

Routed in `.agent/AGENTS.md`, no chain position: `$ci-pipeline` (done),
`$core-framework-detection` (unchanged), `$session-checkpoint` (orchestrator
command, unchanged).

Conditional chain phases:

| Skill | Scaffolding chain | Post-scaffolding chain | Trigger |
| :--- | :--- | :--- | :--- |
| `$requirements-revised-project` | Phase 2A | Phase 1A | Requirements changed |
| `#generate-framework-docs` / `#update-framework-docs` | Phase 3A | Phase 4A.2 | After stack selection; on dependency upgrades or ref bumps |
| `$documentation-plantUML-diagram` | Phase 4D | Phase 4A.3 | During design; new subsystems |
| `#analyze-health` | Phase 9 | Phase 4B.6 | Sprint boundary |
| `$monitoring-observability` | Phase 10 | Phase 4B.7 | Monitoring stack established or overhauled |
| `$deployment-release` | Phase 11 | Phase 4B.8 | Release ready, after sprint close gates |
| `$documentation-project-README` | Phase 12 | Phase 4B.9 | Chain completion; sprint ends |
| `$incident-response` | Phase 13 | Phase 5 | Event driven, any point |
| `$learning-project-tutor` | Phase 14 | Phase 6 | Onboarding |

## How to run this batch

1. Load the target files with `/add` (they need editing):
   `/add .agent/workflows/phases/project-scaffolding-chain/SKILL.md .agent/workflows/phases/post-scaffolding-chain/SKILL.md .agent/workflows/deployment/release/SKILL.md .agent/workflows/deployment/release/SKILL.meta.md .agent/workflows/monitoring/observability/SKILL.meta.md .agent/workflows/incident/response/SKILL.meta.md .agent/workflows/phases/project-scaffolding-chain/SKILL.meta.md .agent/workflows/phases/post-scaffolding-chain/SKILL.meta.md docs/workflow_state.md`
2. Verify every SEARCH block against the fresh file copy before emitting;
   these blocks were drafted against the post-header state of the
   scaffolding chain and the untouched post-scaffolding chain. If an anchor
   does not match, re-draft from the fresh copy and never resend a failed
   block.
3. Apply Part 1 through Part 4 in order (later SEARCH blocks assume earlier
   inserts landed), then run Part 5.
4. Types: **append-after** means the REPLACE section is the SEARCH lines,
   then one blank line, then the INSERT lines. **swap** means the REPLACE
   section is the INSERT block verbatim.
5. Meta rule: the chain metas' `LLM:` lines stay `GLM 5.3 Flash` (named in
   the recorded session); bump the versions shown and set Last Updated from
   the date command's output (2026-12-05 at handover).

## Part 1: project scaffolding chain, remaining edits

Emit each block in order; every SEARCH is verbatim from the file's current
state.

### S1. Phase 2A section after the Phase 2 outputs

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- Core Requirements Document (`core_requirements.md`)
````

INSERT:

````text
### Conditional Phase 2A: Requirements Revision (`$requirements-revised-project`)

[Revised Requirements Prompt](../../requirements/revised-project/SKILL.md)

#### Phase 2A Purpose

Revise the core requirements when they change mid-chain, so downstream phases build on current requirements.

**Trigger (conditional):**

- Requirements changed after Phase 2 produced the core requirements document.

**Required Inputs:**

- The existing Core Requirements Document (Phase 2 output)
- The change description from the user

**Key Outputs → [Feed into Phase 3 and later]:**

- Revised Core Requirements Document (replaces the Phase 2 output)
````

### S2. Phase 3A section after the Phase 3 outputs

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- Technology Stack Document (`tech_stack.md`)
````

INSERT:

````text
### Conditional Phase 3A: Framework Documentation (`#generate-framework-docs` / `#update-framework-docs`)

[Framework Documentation Prompt](../../documentation/framework-docs/SKILL.md)

#### Phase 3A Purpose

Distill the selected framework's documentation into `.agent/specs/` so later phases ground guidance in the detected framework.

**Trigger (conditional):**

- After Phase 3 selects the stack (generate); on dependency upgrades or ref bumps (update).

**Required Inputs:**

- The Technology Stack Document (Phase 3 output)
- Network access to the framework's raw documentation endpoints

**Key Outputs → [Feed into Phase 4 and later]:**

- The framework's distilled spec pack under `.agent/specs/`
````

### S3. Phase 4D section after the Phase 4C scope note

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
In this chain, run the prompt through its planning steps only ([STEP 1]-[STEP 3A], including the design-artifact save); do not proceed to its [STEP 4] implementation. Phase 7A implements the scaffolding stories from Phase 5, which cover the mobile app files from the approved inventory.
````

INSERT:

````text
### Conditional Phase 4D: PlantUML Diagram (`$documentation-plantUML-diagram`)

[PlantUML Diagram Prompt](../../documentation/plantUML-diagram/SKILL.md)

#### Phase 4D Purpose

Document the architecture or a new subsystem as a PlantUML diagram during the design phases.

**Trigger (conditional):**

- During Phase 4/4B design, or to document a new subsystem.

**Required Inputs:**

- The Architecture Design Document (Phase 4 output)
- Relevant source files in context

**Key Outputs → [Feed into Phase 5 and later]:**

- A validated PlantUML diagram file
````

### S4. Phase 9 section after the Phase 8 outputs

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- Pentest findings report; findings route back to Phase 7A for fixes
````

INSERT:

````text
### Phase 9: Codebase Health Check (`#analyze-health`) — Conditional (Sprint Boundary)

[Health Check Prompt](../../code-analysis/health/SKILL.md)

#### Phase 9 Purpose

Run a categorized code quality review at the sprint boundary, after the implementation and testing loop completes.

**Trigger (conditional):**

- Sprint boundary, after Phases 7A/7B complete.

**Required Inputs:**

- The source files under review

**Key Outputs:**

- The health analysis report with categorized findings
````

INSERT (part 2 of 4, Phase 4B.7):

````text
### Phase 4B.7: Monitoring & Observability (`$monitoring-observability`) — Conditional

[Monitoring / Observability Prompt](../../monitoring/observability/SKILL.md)

#### Phase 4B.7 Purpose

Establish or overhaul the monitoring stack so the first release ships with dashboards, alerts, and runbooks in place.

**Trigger (conditional):**

- Establishing or overhauling the monitoring stack, before or with the first release (Phase 4B.8).

**Required Inputs:**

- Services and their user-facing functionality
- Performance expectations and monitoring platform details

**Key Outputs → [Feed into Phase 4B.8]:**

- SLIs/SLOs, dashboards, alert strategy, runbooks, on-call rotation
````

INSERT (part 3 of 4, Phase 4B.8 and 4B.9):

````text
### Phase 4B.8: Deployment & Release (`$deployment-release`) — Conditional (Sprint Close)

[Deployment / Release Prompt](../../deployment/release/SKILL.md)

#### Phase 4B.8 Purpose

Take the verified release safely into production with rollback capability at every stage.

**Trigger (conditional):**

- A release is ready, after the sprint close gates (Phases 4B.4, 4B.5).

**Required Inputs:**

- Release scope, CI/CD pipeline configuration, deployment configuration
- Migration files when the release includes schema changes

**Key Outputs:**

- The deployment runbook set and a confirmed production deployment

### Phase 4B.9: Project README (`$documentation-project-README`) — Conditional (Sprint End)

[Project README Prompt](../../documentation/project-README/SKILL.md)

#### Phase 4B.9 Purpose

Generate or refresh the project README at sprint end.

**Trigger (conditional):**

- Sprint end; refresh the existing README.

**Required Inputs:**

- Package/config files, the existing README when present, the sprint's docs outputs

**Key Outputs:**

- The project README
````

INSERT (part 4 of 4, Phase 5 and Phase 6):

````text
### Phase 5: Incident Response (`$incident-response`) — Conditional (Event Driven)

[Incident Response Prompt](../../incident/response/SKILL.md)

#### Phase 5 Purpose

Run incident command and postmortem facilitation when an incident is active or a postmortem is due.

**Trigger (conditional):**

- An active incident or a postmortem due; can fire at any point in the chain.

**Required Inputs:**

- Incident description and impact evidence
- On-call contacts and runbooks when present

**Key Outputs:**

- The incident timeline, resolution record, and postmortem with action items

### Phase 6: Project Onboarding (`$learning-project-tutor`) — Conditional (Post Chain)

[AI Code Tutor Prompt](../../learning/project-tutor/SKILL.md)

#### Phase 6 Purpose

Onboard a developer through an interactive codebase tutorial built from the chain's outputs.

**Trigger (conditional):**

- Onboarding, once the chain has produced outputs.

**Required Inputs:**

- The target code files or directories (user-provided)

**Key Outputs:**

- The interactive tutorial walkthrough
````

### P10. Execution steps 13 through 18 plus the mid-chain note

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
    - Run once at sprint close only when a deployed staging target exists and written authorization is confirmed
````

INSERT (part 1 of 2, steps 13 through 15):

````text
13. **Run Codebase Health Check (Phase 4B.6, conditional, sprint boundary):**

    ```cmd
    #analyze-health
    ```

    - Run at the sprint boundary after the Phase 4A/4B iteration loop completes

14. **Establish Monitoring & Observability (Phase 4B.7, conditional):**

    ```cmd
    $monitoring-observability
    ```

    - Run when establishing or overhauling the monitoring stack, before or with the first release

15. **Deploy the Release (Phase 4B.8, conditional, sprint close):**

    ```cmd
    $deployment-release
    ```

    - Run when a release is ready, after the sprint close gates (Phases 4B.4, 4B.5)
````

INSERT (part 2 of 2, steps 16 through 18 and the note):

````text
16. **Generate the Project README (Phase 4B.9, conditional, sprint end):**

    ```cmd
    $documentation-project-README
    ```

    - Run at sprint end; refresh the existing README

17. **Run Incident Response (Phase 5, conditional, event driven):**

    ```cmd
    $incident-response
    ```

    - Run when an incident is active or a postmortem is due, at any point in the chain

18. **Onboard with the Code Tutor (Phase 6, conditional, post chain):**

    ```cmd
    $learning-project-tutor
    ```

    - Run for onboarding once the chain has produced outputs

Mid chain conditionals: run `$requirements-revised-project` (Phase 1A) when requirements change, `#generate-framework-docs` / `#update-framework-docs` (Phase 4A.2) on dependency upgrades or ref bumps, and `$documentation-plantUML-diagram` (Phase 4A.3) to document new subsystems.
````

### P11. Verification points 7 through 12 after point 6

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
   - Verify the staging target is deployed and written authorization is confirmed
````

INSERT:

````text
7. **Sprint Boundary → Codebase Health Check (Phase 4B.6, conditional)**
   - Verify the Phase 4A/4B iteration loop is complete
8. **Monitoring → Deployment (Phases 4B.7 → 4B.8, conditional)**
   - Verify the monitoring stack is established before or with the first release
9. **Release Ready → Deployment & Release (Phase 4B.8, conditional)**
   - Verify the sprint close gates (Phases 4B.4, 4B.5) passed
10. **Sprint End → Project README (Phase 4B.9, conditional)**
   - Verify the sprint's documentation outputs are available
11. **Incident Active → Incident Response (Phase 5, conditional)**
   - Verify an incident is active or a postmortem is due
12. **Onboarding → Project Onboarding (Phase 6, conditional)**
   - Verify the chain has produced outputs to build the tutorial from
````

### P12. Quality Gates section swap (SEARCH is the full current section)

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (swap)

SEARCH:

````text
## Quality Gates & Support Services (on demand — not chain phases)

The chain keeps the critical path lean; the following skills are invoked on
demand at defined checkpoints rather than baked into the phases:

| Skill | When to invoke |
| --- | --- |
| `$ci-pipeline` | When designing or changing CI/CD workflows — continuous, per PR/merge, not release-bound |
| `$deployment-release` | When a release is ready — after the sprint-close gates; produces the runbook and executes with rollback triggers |
| `$monitoring-observability` | When establishing or overhauling the monitoring stack — always-on operations, not release-bound |
| `$incident-response` | When an incident is active or a postmortem is due — on-demand operations, not release-bound |
| `#analyze-health` | At sprint boundaries, after the Phase 4A/4B iteration loop completes |
| `$core-framework-detection` | Invoked inside Frontend Design; not run directly |
| `#generate-framework-docs` / `#update-framework-docs` | After stack selection; on dependency upgrades or ref bumps |
| `$documentation-project-README` | After chain completion; refresh at sprint ends |
| `$documentation-plantUML-diagram` | During design phases or to document new subsystems |
| `$requirements-revised-project` | Standalone; revised requirements feed Phase 1 → Phase 2 inputs |
| `$learning-project-tutor` | Onboarding; consumes the chain's outputs |
| `$session-checkpoint` | Between sessions; records chain position |
````

INSERT (the swap replacement):

````text
## Orchestrator Support (not chain phases)

The conditional phases above cover the former on-demand gates. Two support
entries remain outside the phases:

| Skill | When to invoke |
| --- | --- |
| `$core-framework-detection` | Invoked inside Frontend Design; not run directly |
| `$session-checkpoint` | Between sessions; records chain position |

`$ci-pipeline` is routed, not chained: a task touching CI/CD files activates
it via the Conventions Reference Routing row in `.agent/AGENTS.md`.
````

### P13. SDLC Coverage swap (intro line plus the five bullets)

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (swap)

SEARCH:

````text
Record of SDLC areas covered by this chain and its on-demand skills:

- [x] Unit / component / integration / end-to-end testing (unit: Phase 4B.1 per step; component: Phase 4B.2 per UI story; integration: Phase 4B.3 per story; E2E: Phase 4B.4 at sprint close)
- [x] Deployment / release workflow (covered by `$deployment-release`)
- [x] CI/CD pipeline management (covered by `$ci-pipeline`; conventions reference: `.agent/specs/references/ci-cd-best-practices.md`)
- [x] Monitoring / observability (covered by `$monitoring-observability`; deployment-window monitoring: `$deployment-release` STEP 5)
- [x] Incident response (covered by `$incident-response`; on-call rotation and the incident workflow are foundations in `$monitoring-observability` STEP 7)
````

INSERT:

````text
Record of SDLC areas covered by this chain's phases and routed skills:

- [x] Unit / component / integration / end-to-end testing (unit: Phase 4B.1 per step; component: Phase 4B.2 per UI story; integration: Phase 4B.3 per story; E2E: Phase 4B.4 at sprint close)
- [x] Deployment / release workflow (Phase 4B.8, conditional)
- [x] CI/CD pipeline management (routed: `$ci-pipeline` via `.agent/AGENTS.md`; conventions reference: `.agent/specs/references/ci-cd-best-practices.md`)
- [x] Monitoring / observability (Phase 4B.7, conditional; deployment-window monitoring: Phase 4B.8 / `$deployment-release` STEP 5)
- [x] Incident response (Phase 5, conditional; on-call rotation and the incident workflow are foundations in Phase 4B.7 / `$monitoring-observability` STEP 7)
````

## Part 3: ops metas and the release line drop

### G1. Release skill scope line swap

File: `.agent/workflows/deployment/release/SKILL.md` (swap)

SEARCH:

````text
This is an on-demand gate, not a chain phase: invoke it when a release is ready — typically after the sprint-close gates (`$testing-e2e-test`, `$code-security-audit`) — and record its completion via `$session-checkpoint` or the release notes.
````

INSERT:

````text
In the chains this skill is a conditional phase (Phase 11 in the project scaffolding chain, Phase 4B.8 in the post-scaffolding chain): invoke it when a release is ready, after the sprint-close gates (`$testing-e2e-test`, `$code-pentest`), and record its completion via `$session-checkpoint` or the release notes.
````

### G2. Release meta sub-phase swap

File: `.agent/workflows/deployment/release/SKILL.meta.md` (swap)

SEARCH:

````text
- Sub-Phase: Production release (on-demand gate)
````

INSERT:

````text
- Sub-Phase: Production release (conditional chain phase)
````

### G3. Release meta chained workflow swap

File: `.agent/workflows/deployment/release/SKILL.meta.md` (swap)

SEARCH:

````text
- Chained Workflow: No (on-demand gate, not a chain phase)
````

INSERT:

````text
- Chained Workflow: Yes (conditional phase: Phase 11 scaffolding, Phase 4B.8 post-scaffolding)
````

### G4. Release meta sync notes and version swap

File: `.agent/workflows/deployment/release/SKILL.meta.md` (swap)

SEARCH:

````text
- On-demand gate, not a chain phase: invoked when a release is ready, after the sprint-close gates; referenced from both chains' Quality Gates tables.
- Covers the deployment TODO item in both chains; CI/CD pipeline design is `$ci-pipeline` (this skill verifies the production sequence in STEP 2 only) and always-on monitoring is `$monitoring-observability` (this skill defines release-specific triggers and logging in STEP 5 only).
- The sentinel line `<!-- sentinel: deployment/release -->` must remain the final content line of SKILL.md; the orchestrator quotes it to detect truncated loads.

## Version

- Current Version: 1.0.1
- Last Updated: 2026-12-05
- Stability: Experimental
````

INSERT:

````text
- Conditional chain phase: Phase 11 in the project scaffolding chain, Phase 4B.8 in the post-scaffolding chain; invoked when a release is ready, after the sprint-close gates.
- Covers the deployment TODO item in both chains; CI/CD pipeline design is `$ci-pipeline` (this skill verifies the production sequence in STEP 2 only) and always-on monitoring is `$monitoring-observability` (this skill defines release-specific triggers and logging in STEP 5 only).
- The sentinel line `<!-- sentinel: deployment/release -->` must remain the final content line of SKILL.md; the orchestrator quotes it to detect truncated loads.

## Version

- Current Version: 1.0.2
- Last Updated: 2026-12-05
- Stability: Experimental
````

## Part 4: chain metas

### H1. Scaffolding chain meta phase command list swap

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.meta.md` (swap)

SEARCH:

````text
- Phase commands (`$planning-vision-statement`, `$requirements-initial-project`, `$architecture-tech-stack`, `$architecture-design`, `$architecture-frontend-design`, `$architecture-mobile-app-design`, `$planning-scaffolding-sprint-story`, `$planning-story-analysis S<X.Y>`, `$code-implementation S<X.Y> [step-number]`, `$testing-unit-test S<X.Y> [step-number]`, `$code-review [path]`, `$code-pentest`, `$code-dependency-management`): activate the corresponding phase. The authoritative command table lives in SKILL.md.
````

INSERT:

````text
- Phase commands (`$planning-vision-statement`, `$requirements-initial-project`, `$requirements-revised-project`, `$architecture-tech-stack`, `#generate-framework-docs` / `#update-framework-docs`, `$architecture-design`, `$documentation-plantUML-diagram`, `$architecture-frontend-design`, `$architecture-mobile-app-design`, `$planning-scaffolding-sprint-story`, `$planning-story-analysis S<X.Y>`, `$code-implementation S<X.Y> [step-number]`, `$code-review [path]`, `$testing-unit-test S<X.Y> [step-number]`, `$testing-component-test S<X.Y>`, `$testing-integration-test S<X.Y>`, `$testing-e2e-test`, `$code-pentest`, `$code-dependency-management`, `#analyze-health`, `$monitoring-observability`, `$deployment-release`, `$documentation-project-README`, `$incident-response`, `$learning-project-tutor`): activate the corresponding phase. The authoritative command table lives in SKILL.md.
````

### H2. Scaffolding chain meta gotchas addition

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.meta.md` (append-after)

SEARCH:

````text
- `$code-pentest` (Phase 8) is conditional: activate it only at sprint close, with a deployed staging target and written authorization.
````

INSERT:

````text
- The conditional phases 2A, 3A, 4D, and 9 through 14 run only when their trigger fires; `$incident-response` (Phase 13) is event driven and can fire at any point.
````

### H3. Scaffolding chain meta version swap

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.meta.md` (swap)

SEARCH:

````text
- Current Version: 1.9.2
- Last Updated: 2026-12-05
- Stability: Experimental
````

INSERT:

````text
- Current Version: 1.10.0
- Last Updated: 2026-12-05
- Stability: Experimental
````

### H4. Post-scaffolding chain meta phase command list swap

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.meta.md` (swap)

SEARCH:

````text
- Phase commands (`$planning-implementation-analysis`, `$planning-sprint-story`, `$architecture-frontend-design`, `$architecture-mobile-app-design`, `$planning-story-analysis S<X.Y>`, `$code-implementation S<X.Y> [step-number]`, `$testing-unit-test S<X.Y> [step-number]`, `$code-review [path]`, `$code-pentest`, `$code-dependency-management`): activate the corresponding phase. The authoritative command table lives in SKILL.md.
````

INSERT:

````text
- Phase commands (`$planning-implementation-analysis`, `$planning-sprint-story`, `$requirements-revised-project`, `$architecture-frontend-design`, `$architecture-mobile-app-design`, `$planning-story-analysis S<X.Y>`, `$code-implementation S<X.Y> [step-number]`, `#generate-framework-docs` / `#update-framework-docs`, `$documentation-plantUML-diagram`, `$code-review [path]`, `$testing-unit-test S<X.Y> [step-number]`, `$testing-component-test S<X.Y>`, `$testing-integration-test S<X.Y>`, `$testing-e2e-test`, `$code-pentest`, `$code-dependency-management`, `#analyze-health`, `$monitoring-observability`, `$deployment-release`, `$documentation-project-README`, `$incident-response`, `$learning-project-tutor`): activate the corresponding phase. The authoritative command table lives in SKILL.md.
````

### H5. Post-scaffolding chain meta gotchas addition

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.meta.md` (append-after)

SEARCH:

````text
- `$code-pentest` (Phase 4B.5) is conditional: activate it only at sprint close, with a deployed staging target and written authorization.
````

INSERT:

````text
- The conditional phases 1A, 4A.2, 4A.3, 4B.6 through 4B.9, 5, and 6 run only when their trigger fires; `$incident-response` (Phase 5) is event driven and can fire at any point.
````

### H6. Post-scaffolding chain meta version swap

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.meta.md` (swap)

SEARCH:

````text
- Current Version: 1.11.1
- Last Updated: 2026-12-05
- Stability: Experimental
````

INSERT:

````text
- Current Version: 1.12.0
- Last Updated: 2026-12-05
- Stability: Experimental
````

## Part 5: verification, state file, commit

1. Apply the final state block below (spec format: swap the three lines).
2. Run the two verification commands and paste the tails.
3. Run the commit command, replacing the two `<...>` placeholders in the
   body with the pasted tails. The command stages the nine step files,
   removes this plan file with `git rm`, and pushes.

Final state block:

File: `docs/workflow_state.md` (swap)

SEARCH:

````text
- Last completed: chain integration stage 1 applied and verified (routing row, ci meta 1.0.2, scaffolding chain headers; S1.7 suite 6 passed, full suite 344 passed).
- Next: apply the remaining chain integration edits from docs/plans/chain-integration-batch.md (Parts 1 through 4), then run Part 5's verification and the single commit, which also removes the batch file.
- Reload to resume: docs/plans/chain-integration-batch.md; .agent/workflows/phases/project-scaffolding-chain/SKILL.md; .agent/workflows/phases/post-scaffolding-chain/SKILL.md; .agent/workflows/deployment/release/SKILL.md; .agent/workflows/deployment/release/SKILL.meta.md; .agent/workflows/monitoring/observability/SKILL.meta.md; .agent/workflows/incident/response/SKILL.meta.md; .agent/workflows/phases/project-scaffolding-chain/SKILL.meta.md; .agent/workflows/phases/post-scaffolding-chain/SKILL.meta.md; docs/workflow_state.md.
````

INSERT:

````text
- Last completed: chain integration applied and verified (both chains restructured, three ops metas reclassified, release line dropped, chain metas bumped; S1.7 suite and full suite green).
- Next: rename plan Step 7 (GitHub rename, origin remote update, release) stays pending with you; the release ships the chain integration.
- Reload to resume: docs/workflow_state.md.
````

Verification commands:

```bash
bash -o pipefail -c "python3 -m pytest --exitfirst tests/test_s1_7_step1.py tests/test_s1_7_step2.py tests/test_s1_7_step3.py 2>&1 | tail -n 50"
```

```bash
bash -o pipefail -c "python3 -m pytest --exitfirst 2>&1 | tail -n 50"
```

Commit command (one physical line):

```bash
git --no-pager log -1 --format='%h %d %s' && [ "$(git --no-pager status --porcelain | sort | tr -d '\n')" = " M .agent/workflows/deployment/release/SKILL.md M .agent/workflows/deployment/release/SKILL.meta.md M .agent/workflows/incident/response/SKILL.meta.md M .agent/workflows/monitoring/observability/SKILL.meta.md M .agent/workflows/phases/post-scaffolding-chain/SKILL.md M .agent/workflows/phases/post-scaffolding-chain/SKILL.meta.md M .agent/workflows/phases/project-scaffolding-chain/SKILL.md M .agent/workflows/phases/project-scaffolding-chain/SKILL.meta.md M docs/workflow_state.md" ] && git --no-pager rm docs/plans/chain-integration-batch.md && git --no-pager add .agent/workflows/deployment/release/SKILL.md .agent/workflows/deployment/release/SKILL.meta.md .agent/workflows/incident/response/SKILL.meta.md .agent/workflows/monitoring/observability/SKILL.meta.md .agent/workflows/phases/post-scaffolding-chain/SKILL.md .agent/workflows/phases/post-scaffolding-chain/SKILL.meta.md .agent/workflows/phases/project-scaffolding-chain/SKILL.md .agent/workflows/phases/project-scaffolding-chain/SKILL.meta.md docs/workflow_state.md && git --no-pager commit -m "feat(workflows): integrate conditional phases into both chains" -m "Chain integration record: both chains carry the nine conditional phases (scaffolding: 2A, 3A, 4D, 9 through 14; post-scaffolding: 1A, 4A.2, 4A.3, 4B.6 through 4B.9, 5, 6), the Quality Gates tables shrink to orchestrator support, the release skill drops its on-demand line as conditional Phase 11 and Phase 4B.8, and the three ops metas plus both chain metas are reclassified and bumped." -m "Verified: bash -o pipefail -c 'python3 -m pytest --exitfirst tests/test_s1_7_step1.py tests/test_s1_7_step2.py tests/test_s1_7_step3.py 2>&1 | tail -n 50' reported <S1.7 result>; the same wrapper over the full suite reported <full result>." -m "Conclusion: every workflow skill is either a conditional chain phase or routed via .agent/AGENTS.md; the batch plan file is removed with this commit." && git --no-pager push origin main && echo OK || { echo FAILED; git --no-pager status --porcelain; }
```

### G5. Monitoring meta sub-phase swap

File: `.agent/workflows/monitoring/observability/SKILL.meta.md` (swap)

SEARCH:

````text
- Sub-Phase: Always-on monitoring stack (on demand)
````

INSERT:

````text
- Sub-Phase: Always-on monitoring stack (conditional chain phase)
````

### G6. Monitoring meta chained workflow swap

File: `.agent/workflows/monitoring/observability/SKILL.meta.md` (swap)

SEARCH:

````text
- Chained Workflow: No (on-demand skill, not a chain phase)
````

INSERT:

````text
- Chained Workflow: Yes (conditional phase: Phase 10 scaffolding, Phase 4B.7 post-scaffolding)
````

### G7. Monitoring meta sync notes and version swap

File: `.agent/workflows/monitoring/observability/SKILL.meta.md` (swap)

SEARCH:

````text
- On-demand skill, not a chain phase: referenced from both chains' Quality Gates tables; always-on cadence, not release-bound.
- Covers the monitoring/observability TODO item in both chains; release-specific rollback triggers stay in `$deployment-release` STEP 5; incident command and postmortem facilitation is covered by `$incident-response`, whose foundations are this skill's STEP 7.
- The sentinel line `<!-- sentinel: monitoring/observability -->` must remain the final content line of SKILL.md; the orchestrator quotes it to detect truncated loads.

## Version

- Current Version: 1.1.1
- Last Updated: 2026-12-05
- Stability: Experimental
````

INSERT:

````text
- Conditional chain phase: Phase 10 in the project scaffolding chain, Phase 4B.7 in the post-scaffolding chain; always-on cadence, not release-bound.
- Covers the monitoring/observability TODO item in both chains; release-specific rollback triggers stay in `$deployment-release` STEP 5; incident command and postmortem facilitation is covered by `$incident-response`, whose foundations are this skill's STEP 7.
- The sentinel line `<!-- sentinel: monitoring/observability -->` must remain the final content line of SKILL.md; the orchestrator quotes it to detect truncated loads.

## Version

- Current Version: 1.1.2
- Last Updated: 2026-12-05
- Stability: Experimental
````

### G8. Incident meta chained workflow swap

File: `.agent/workflows/incident/response/SKILL.meta.md` (swap)

SEARCH:

````text
- Chained Workflow: No (on-demand skill, not a chain phase)
````

INSERT:

````text
- Chained Workflow: Yes (conditional phase: Phase 13 scaffolding, Phase 5 post-scaffolding)
````

### G9. Incident meta sync notes and version swap

File: `.agent/workflows/incident/response/SKILL.meta.md` (swap)

SEARCH:

````text
- On-demand skill, not a chain phase: referenced from both chains' Quality Gates tables; runs when an incident is active or a postmortem is due.
- Closes the Incident response TODO item in both chains' SDLC Gaps sections; on-call rotation and the incident workflow from `$monitoring-observability` STEP 7 are its foundations.
- Release-specific rollback triggers stay in `$deployment-release` STEP 5; this skill consumes them during mitigation but does not redefine them.
- Postmortem action items feed the next sprint via `$planning-sprint-story` in the post-scaffolding chain.
- The sentinel line `<!-- sentinel: incident/response -->` must remain the final content line of SKILL.md; the orchestrator quotes it to detect truncated loads.

## Version

- Current Version: 1.0.1
- Last Updated: 2026-12-05
- Stability: Experimental
````

INSERT:

````text
- Conditional chain phase: Phase 13 in the project scaffolding chain, Phase 5 in the post-scaffolding chain; event driven, runs when an incident is active or a postmortem is due.
- Covers the Incident response item in both chains' SDLC Coverage sections; on-call rotation and the incident workflow from `$monitoring-observability` STEP 7 are its foundations.
- Release-specific rollback triggers stay in `$deployment-release` STEP 5; this skill consumes them during mitigation but does not redefine them.
- Postmortem action items feed the next sprint via `$planning-sprint-story` in the post-scaffolding chain.
- The sentinel line `<!-- sentinel: incident/response -->` must remain the final content line of SKILL.md; the orchestrator quotes it to detect truncated loads.

## Version

- Current Version: 1.0.2
- Last Updated: 2026-12-05
- Stability: Experimental
````

### S5. Phase 10 section after the Phase 9 outputs

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- The health analysis report with categorized findings
````

INSERT:

````text
### Phase 10: Monitoring & Observability (`$monitoring-observability`) — Conditional

[Monitoring / Observability Prompt](../../monitoring/observability/SKILL.md)

#### Phase 10 Purpose

Establish or overhaul the monitoring stack so the first release ships with dashboards, alerts, and runbooks in place.

**Trigger (conditional):**

- Establishing or overhauling the monitoring stack, before or with the first release (Phase 11).

**Required Inputs:**

- Services and their user-facing functionality
- Performance expectations and monitoring platform details

**Key Outputs → [Feed into Phase 11]:**

- SLIs/SLOs, dashboards, alert strategy, runbooks, on-call rotation
````

### S6. Phase 11 section after the Phase 10 outputs

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- SLIs/SLOs, dashboards, alert strategy, runbooks, on-call rotation
````

INSERT:

````text
### Phase 11: Deployment & Release (`$deployment-release`) — Conditional (Sprint Close)

[Deployment / Release Prompt](../../deployment/release/SKILL.md)

#### Phase 11 Purpose

Take the verified release safely into production with rollback capability at every stage.

**Trigger (conditional):**

- A release is ready, after the sprint close gates (Phases 7B.4, 8).

**Required Inputs:**

- Release scope, CI/CD pipeline configuration, deployment configuration
- Migration files when the release includes schema changes

**Key Outputs:**

- The deployment runbook set and a confirmed production deployment
````

### S7. Phase 12 section after the Phase 11 outputs

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- The deployment runbook set and a confirmed production deployment
````

INSERT:

````text
### Phase 12: Project README (`$documentation-project-README`) — Conditional (Chain Completion)

[Project README Prompt](../../documentation/project-README/SKILL.md)

#### Phase 12 Purpose

Generate or refresh the project README at chain completion.

**Trigger (conditional):**

- Chain completion; refresh at sprint ends.

**Required Inputs:**

- Package/config files, the existing README when present, the chain's docs outputs

**Key Outputs:**

- The project README
````

### S8. Phase 13 section after the Phase 12 outputs

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- The project README
````

INSERT:

````text
### Phase 13: Incident Response (`$incident-response`) — Conditional (Event Driven)

[Incident Response Prompt](../../incident/response/SKILL.md)

#### Phase 13 Purpose

Run incident command and postmortem facilitation when an incident is active or a postmortem is due.

**Trigger (conditional):**

- An active incident or a postmortem due; can fire at any point in the chain.

**Required Inputs:**

- Incident description and impact evidence
- On-call contacts and runbooks when present

**Key Outputs:**

- The incident timeline, resolution record, and postmortem with action items
````

### S9. Phase 14 section after the Phase 13 outputs

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- The incident timeline, resolution record, and postmortem with action items
````

INSERT:

````text
### Phase 14: Project Onboarding (`$learning-project-tutor`) — Conditional (Post Chain)

[AI Code Tutor Prompt](../../learning/project-tutor/SKILL.md)

#### Phase 14 Purpose

Onboard a developer through an interactive codebase tutorial built from the chain's outputs.

**Trigger (conditional):**

- Onboarding, once the chain has produced outputs.

**Required Inputs:**

- The target code files or directories (user-provided)

**Key Outputs:**

- The interactive tutorial walkthrough
````

### S10. Execution steps 15 and 16 after step 14

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
    - Run once at sprint close only when a deployed staging target exists and written authorization is confirmed
````

INSERT:

````text
15. **Run Codebase Health Check (Phase 9, conditional, sprint boundary):**

    ```cmd
    #analyze-health
    ```

    - Run at the sprint boundary after the Phase 7A/7B iteration loop completes

16. **Establish Monitoring & Observability (Phase 10, conditional):**

    ```cmd
    $monitoring-observability
    ```

    - Run when establishing or overhauling the monitoring stack, before or with the first release
````

### S11. Execution steps 17 and 18 after step 16

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
    - Run when establishing or overhauling the monitoring stack, before or with the first release
````

INSERT:

````text
17. **Deploy the Release (Phase 11, conditional, sprint close):**

    ```cmd
    $deployment-release
    ```

    - Run when a release is ready, after the sprint close gates (Phases 7B.4, 8)

18. **Generate the Project README (Phase 12, conditional, chain completion):**

    ```cmd
    $documentation-project-README
    ```

    - Run at chain completion; refresh at sprint ends
````

### S12. Execution steps 19 and 20 plus the mid-chain note

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
    - Run at chain completion; refresh at sprint ends
````

INSERT:

````text
19. **Run Incident Response (Phase 13, conditional, event driven):**

    ```cmd
    $incident-response
    ```

    - Run when an incident is active or a postmortem is due, at any point in the chain

20. **Onboard with the Code Tutor (Phase 14, conditional, post chain):**

    ```cmd
    $learning-project-tutor
    ```

    - Run for onboarding once the chain has produced outputs

Mid chain conditionals: run `$requirements-revised-project` (Phase 2A) when requirements change, `#generate-framework-docs` / `#update-framework-docs` (Phase 3A) after stack selection or on dependency upgrades, and `$documentation-plantUML-diagram` (Phase 4D) during the design phases.
````

### S13. Chain Dependencies rows after the Phase 8 row

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
| Phase 8: Penetration Testing (conditional) | Pentest findings report routed to Phase 7A |
````

INSERT:

````text
| Phase 2A: Requirements Revision (conditional) | Revised Core Requirements Document |
| Phase 3A: Framework Documentation (conditional) | Distilled framework spec pack under `.agent/specs/` |
| Phase 4D: PlantUML Diagram (conditional) | Validated PlantUML diagram file |
| Phase 9: Codebase Health Check (conditional) | Health analysis report |
| Phase 10: Monitoring & Observability (conditional) | Monitoring stack artifacts (SLIs/SLOs, dashboards, alerts, runbooks) |
| Phase 11: Deployment & Release (conditional) | Deployment runbook set and confirmed deployment |
| Phase 12: Project README (conditional) | Project README |
| Phase 13: Incident Response (conditional) | Incident timeline, resolution record, postmortem |
| Phase 14: Project Onboarding (conditional) | Interactive tutorial walkthrough |
````

### S14. Verification points 11 through 16 after point 10

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
    - Verify the staging target is deployed and written authorization is confirmed
````

INSERT:

````text
11. **Sprint Boundary → Codebase Health Check (Phase 9, conditional)**

    - Verify the Phase 7A/7B iteration loop is complete

12. **Monitoring → Deployment (Phases 10 → 11, conditional)**

    - Verify the monitoring stack is established before or with the first release

13. **Release Ready → Deployment & Release (Phase 11, conditional)**

    - Verify the sprint close gates (Phases 7B.4, 8) passed

14. **Chain Completion → Project README (Phase 12, conditional)**

    - Verify the chain's documentation outputs are available

15. **Incident Active → Incident Response (Phase 13, conditional)**

    - Verify an incident is active or a postmortem is due

16. **Onboarding → Project Onboarding (Phase 14, conditional)**

    - Verify the chain has produced outputs to build the tutorial from
````

### S15. Quality Gates section swap (SEARCH is the full current section)

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (swap)

SEARCH:

````text
## Quality Gates & Support Services (on demand — not chain phases)

The chain keeps the critical path lean; the following skills are invoked on
demand at defined checkpoints rather than baked into the phases:

| Skill | When to invoke |
| --- | --- |
| `$ci-pipeline` | When designing or changing CI/CD workflows — continuous, per PR/merge, not release-bound |
| `$deployment-release` | When a release is ready — after the sprint-close gates; produces the runbook and executes with rollback triggers |
| `$monitoring-observability` | When establishing or overhauling the monitoring stack — always-on operations, not release-bound |
| `$incident-response` | When an incident is active or a postmortem is due — on-demand operations, not release-bound |
| `#analyze-health` | At sprint boundaries, after the Phase 7A/7B iteration loop completes |
| `$core-framework-detection` | Invoked inside Frontend Design (Phase 4B); not run directly |
| `#generate-framework-docs` / `#update-framework-docs` | After Phase 3 (stack selected); on dependency upgrades or ref bumps |
| `$documentation-project-README` | After chain completion; refresh at sprint ends |
| `$documentation-plantUML-diagram` | During Phase 4/4B design or to document new subsystems |
| `$requirements-revised-project` | Standalone; revised requirements replace the Phase 2 output when used mid-chain |
| `$learning-project-tutor` | Onboarding; consumes the chain's outputs |
| `$session-checkpoint` | Between sessions; records chain position |
````

INSERT (the swap replacement):

````text
## Orchestrator Support (not chain phases)

The conditional phases above cover the former on-demand gates. Two support
entries remain outside the phases:

| Skill | When to invoke |
| --- | --- |
| `$core-framework-detection` | Invoked inside Frontend Design (Phase 4B); not run directly |
| `$session-checkpoint` | Between sessions; records chain position |

`$ci-pipeline` is routed, not chained: a task touching CI/CD files activates
it via the Conventions Reference Routing row in `.agent/AGENTS.md`.
````

### S16. SDLC Coverage swap (intro line plus the five bullets)

File: `.agent/workflows/phases/project-scaffolding-chain/SKILL.md` (swap)

SEARCH:

````text
Record of SDLC areas covered by this chain and its on-demand skills:

- [x] Unit / component / integration / end-to-end testing (unit: Phase 7B.1 per step; component: Phase 7B.2 per UI story; integration: Phase 7B.3 per story; E2E: Phase 7B.4 at sprint close)
- [x] Deployment / release workflow (covered by `$deployment-release`)
- [x] CI/CD pipeline management (covered by `$ci-pipeline`; conventions reference: `.agent/specs/references/ci-cd-best-practices.md`)
- [x] Monitoring / observability (covered by `$monitoring-observability`; deployment-window monitoring: `$deployment-release` STEP 5)
- [x] Incident response (covered by `$incident-response`; on-call rotation and the incident workflow are foundations in `$monitoring-observability` STEP 7)
````

INSERT:

````text
Record of SDLC areas covered by this chain's phases and routed skills:

- [x] Unit / component / integration / end-to-end testing (unit: Phase 7B.1 per step; component: Phase 7B.2 per UI story; integration: Phase 7B.3 per story; E2E: Phase 7B.4 at sprint close)
- [x] Deployment / release workflow (Phase 11, conditional)
- [x] CI/CD pipeline management (routed: `$ci-pipeline` via `.agent/AGENTS.md`; conventions reference: `.agent/specs/references/ci-cd-best-practices.md`)
- [x] Monitoring / observability (Phase 10, conditional; deployment-window monitoring: Phase 11 / `$deployment-release` STEP 5)
- [x] Incident response (Phase 13, conditional; on-call rotation and the incident workflow are foundations in Phase 10 / `$monitoring-observability` STEP 7)
````

## Part 2: post-scaffolding chain, all edits

Emit each block in order; every SEARCH is verbatim from the file's current
state.

### P1. Command list additions after the dependency management line

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- `$code-dependency-management` - Activates conditional dependency management during implementation (`.agent/workflows/code/dependency-management/SKILL.md`)
````

INSERT:

````text
- `$requirements-revised-project` - Activates conditional Phase 1A: Requirements Revision (`.agent/workflows/requirements/revised-project/SKILL.md`)
- `#generate-framework-docs` / `#update-framework-docs` - Activates conditional Phase 4A.2: Framework Documentation Update (`.agent/workflows/documentation/framework-docs/SKILL.md`)
- `$documentation-plantUML-diagram` - Activates conditional Phase 4A.3: Subsystem Diagram (`.agent/workflows/documentation/plantUML-diagram/SKILL.md`)
- `#analyze-health` - Activates conditional Phase 4B.6: Codebase Health Check (`.agent/workflows/code-analysis/health/SKILL.md`)
- `$monitoring-observability` - Activates conditional Phase 4B.7: Monitoring & Observability (`.agent/workflows/monitoring/observability/SKILL.md`)
- `$deployment-release` - Activates conditional Phase 4B.8: Deployment & Release (`.agent/workflows/deployment/release/SKILL.md`)
- `$documentation-project-README` - Activates conditional Phase 4B.9: Project README (`.agent/workflows/documentation/project-README/SKILL.md`)
- `$incident-response` - Activates conditional Phase 5: Incident Response (`.agent/workflows/incident/response/SKILL.md`)
- `$learning-project-tutor` - Activates conditional Phase 6: Project Onboarding (`.agent/workflows/learning/project-tutor/SKILL.md`)
````

### P2. Gotchas additions after the skip warning

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- If you skip a phase, the next phase may not have the required input and should prompt you to run the missing phase first.
````

INSERT:

````text
- The conditional phases (1A, 4A.2, 4A.3, 4B.6 through 4B.9, 5, 6) run only when their trigger fires; skip otherwise and continue on the main sequence.
- `$incident-response` (Phase 5) is event driven: run it when an incident is active or a postmortem is due, at any point in the chain.
````

### P3. Phase table rows after the dependency management row

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
| `$code-dependency-management` | Conditional: Dependency Management |
````

INSERT:

````text
| `$requirements-revised-project` | Conditional: Phase 1A Requirements Revision |
| `#generate-framework-docs` / `#update-framework-docs` | Conditional: Phase 4A.2 Framework Documentation Update |
| `$documentation-plantUML-diagram` | Conditional: Phase 4A.3 Subsystem Diagram |
| `#analyze-health` | Conditional: Phase 4B.6 Codebase Health Check |
| `$monitoring-observability` | Conditional: Phase 4B.7 Monitoring & Observability |
| `$deployment-release` | Conditional: Phase 4B.8 Deployment & Release |
| `$documentation-project-README` | Conditional: Phase 4B.9 Project README |
| `$incident-response` | Conditional: Phase 5 Incident Response (event driven) |
| `$learning-project-tutor` | Conditional: Phase 6 Project Onboarding |
````

### P4. Chain Completion Checklist additions after the dependency item

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- [ ] Conditional Dependency Management completed only if a new dependency was introduced.
````

INSERT:

````text
- [ ] Conditional Phase 4B.6 Codebase Health Check completed at the sprint boundary.
- [ ] Conditional Phase 4B.7 Monitoring & Observability completed when the monitoring stack was established or overhauled.
- [ ] Conditional Phase 4B.8 Deployment & Release completed when a release shipped.
- [ ] Conditional Phase 4B.9 Project README completed at sprint end.
- [ ] Conditional Phase 5 Incident Response completed for each active incident or due postmortem.
- [ ] Conditional Phase 6 Project Onboarding completed when onboarding was requested.
````

### P5. Workflow diagram tail after the Phase 4B.5 line

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
Phase 4B.5: Penetration Testing (conditional, sprint close)
```
````

INSERT:

````text
↓ [Sprint boundary; conditional]
Phase 4B.6: Codebase Health Check (conditional)
↓ [When establishing or overhauling the monitoring stack; conditional]
Phase 4B.7: Monitoring & Observability (conditional)
↓ [When a release is ready; conditional]
Phase 4B.8: Deployment & Release (conditional)
↓ [Sprint end; conditional]
Phase 4B.9: Project README (conditional)

Event driven, any point: Phase 5: Incident Response (conditional)
Post chain, onboarding: Phase 6: Project Onboarding (conditional)
Mid chain conditionals: Phase 1A (requirements changed), Phase 4A.2 (framework docs on dependency upgrades), Phase 4A.3 (PlantUML for new subsystems)
````

### P6. Phase 1A section after the Phase 1 outputs

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- Implementation Status Report (`implementation_status.md`)
````

INSERT:

````text
### Conditional Phase 1A: Requirements Revision (`$requirements-revised-project`)

[Revised Requirements Prompt](../../requirements/revised-project/SKILL.md)

#### Phase 1A Purpose

Revise the project requirements when they change, so the sprint builds on current requirements.

**Trigger (conditional):**

- Requirements changed; the revised document feeds Phase 1's analysis and Phase 2's stories.

**Required Inputs:**

- The existing requirements document and the change description from the user

**Key Outputs → [Feed into Phase 1 and Phase 2]:**

- Revised requirements document
````

### P7. Phase 4A.2 section before the Phase 4A.1 heading

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (insert-before the last SEARCH line)

SEARCH:

````text
### Phase 4A.1: Code Review (`$code-review [path]`) — Conditional (Per Step)
````

INSERT:

````text
### Conditional Phase 4A.2: Framework Documentation Update (`#generate-framework-docs` / `#update-framework-docs`)

[Framework Documentation Prompt](../../documentation/framework-docs/SKILL.md)

#### Phase 4A.2 Purpose

Refresh the distilled framework docs when an implementation step upgrades a dependency or bumps the framework ref.

**Trigger (conditional):**

- A Phase 4A step crosses a dependency upgrade or ref bump.

**Required Inputs:**

- The distilled spec pack under `.agent/specs/`
- The dependency or ref change from the step

**Key Outputs → [Feed into later steps]:**

- The updated framework spec pack

````

### P8. Phase 4A.3 section before the Phase 4A.1 heading

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (insert-before the last SEARCH line)

SEARCH:

````text
### Phase 4A.1: Code Review (`$code-review [path]`) — Conditional (Per Step)
````

INSERT:

````text
### Conditional Phase 4A.3: Subsystem Diagram (`$documentation-plantUML-diagram`)

[PlantUML Diagram Prompt](../../documentation/plantUML-diagram/SKILL.md)

#### Phase 4A.3 Purpose

Document a new subsystem introduced by the sprint as a PlantUML diagram.

**Trigger (conditional):**

- A Phase 4A step introduces a new subsystem.

**Required Inputs:**

- The new subsystem's implementation files

**Key Outputs:**

- A validated PlantUML diagram file

````

### P9. Sprint close sections 4B.6 through 4B.9, 5, and 6 after the Phase 4B.5 outputs

File: `.agent/workflows/phases/post-scaffolding-chain/SKILL.md` (append-after)

SEARCH:

````text
- Pentest findings report; findings route back to Phase 4A for fixes
````

INSERT (part 1 of 4, Phase 4B.6):

````text
### Phase 4B.6: Codebase Health Check (`#analyze-health`) — Conditional (Sprint Boundary)

[Health Check Prompt](../../code-analysis/health/SKILL.md)

#### Phase 4B.6 Purpose

Run a categorized code quality review at the sprint boundary, after the Phase 4A/4B iteration loop completes.

**Trigger (conditional):**

- Sprint boundary, after Phases 4A/4B complete.

**Required Inputs:**

- The source files under review

**Key Outputs:**

- The health analysis report with categorized findings
````
