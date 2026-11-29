# Technology Stack Documentation

## Core Technology

- Aider v0.86.2 (via `paulgauthier/aider-full:v0.86.2@sha256:ba4d51b3c846b89d0f261f88dd712b9ce62968d3844c73fe2b3353ae65b11ea4`)

## Required Dependencies

### Environment Containerization

- Docker (CLI & Compose Plugin)
  - Purpose: Providing the Dockerized environment for running Aider and allowing Aider to run docker commands.
  - Chosen because: Standard containerization tool required to fulfill REQ-FR-ENV-1 and REQ-FR-ENV-3.

### Launch Scripting

- Bash
  - Purpose: Providing the single `.sh` script to launch the environment, manage container lifecycle, and map local repositories.
  - Chosen because: Standard shell scripting required to fulfill REQ-FR-ENV-2 and REQ-NFR-USAB-1.

### Launch Runtime

- Python (3.12.12)
  - Purpose: Provide structured language for the `.agent/launcher.py` file used for launching the aider container.
  - Chosen because: Standard runtime required to execute the Python launcher (`.agent/launcher.py`); the exact version is the verified host runtime used for development and testing of this project (see Version Lock Rationale).

### Workflow Orchestration

- AGENT.md (Configuration)
  - Purpose: Orchestrating Aider through the prompt library and enforcing SDLC best practices.
  - Chosen because: Native markdown format supported by Aider to fulfill REQ-FR-WF-2, REQ-FR-WF-3, REQ-FR-TM-1, and REQ-FR-TM-2.

## Compatibility Matrix

| Dependency             | Version | Aider (v0.86.2) | Docker | Bash | Python | AGENT.md |
| :---                   | :---    | :---            | :---   | :--- | :---   | :---     |
| Docker                 | N/A     | ✓               | -      | ✓    | ✓      | ✓        |
| Bash                   | N/A     | ✓               | ✓      | -    | ✓      | ✓        |
| Python (host pin)      | 3.12.12 | ✓               | ✓      | ✓    | ✓      | -        |
| Python (package floor) | >=3.12  | ✓               | ✓      | ✓    | ✓      | -        |
| AGENT.md               | N/A     | ✓               | ✓      | ✓    | ✓      | -        |

## Version Lock Rationale

All versions are exact (e.g., "1.2.3" not "^1.2.3") to ensure:

- Consistent behavior across environments
- Predictable dependency resolution
- Reproducible builds

Scope: the exact-pin rule covers the references this project controls — the
base image, the host Python runtime, GitHub Actions, and the image-internal
tools listed under "Image-Internal Component Pins" below. Components managed
by their own ecosystems follow those conventions and are recorded with their
pin nature in the same table: Debian-managed packages track the base image's
bookworm repository, Node.js is pinned to its major line via NodeSource's
signed apt repository, and mermaid-cli is exact-pinned.

The base image is pinned to tag + manifest-list digest: `paulgauthier/aider-full:v0.86.2@sha256:ba4d51b3c846b89d0f261f88dd712b9ce62968d3844c73fe2b3353ae65b11ea4`. `v0.86.2` is the newest stable release tag; mutable references (`latest`, `dev`, `main`) are deliberately avoided so all Aider dependencies are correctly configured and builds are reproducible. Docker and Bash versions are provided by the host system and base image respectively. The host system requires Python 3.12.12 to execute the launcher script `.agent/launcher.py`, which uses only the Python standard library. The exact version is the runtime verified on the development host used to build and test this project (`python3 --version` reported `Python 3.12.12`); it is pinned exactly rather than as a range so the documented host requirement is reproducible, consistent with the pin philosophy applied to the base image and GitHub Actions.

Release tooling enforces this philosophy: `scripts/release.sh` is the repeatable release entry point, and the CI `release-tag-guard` job fails any `v*` tag push whose tag disagrees with the pinned `DEFAULT_REF` in `scripts/install.sh`.

### Verified Action Pins

GitHub Actions `uses` references are pinned to full-length commit SHAs and verified against their upstream tags before merge; the verification procedure is documented in "SHA pinning verification" in `.agent/specs/references/ci-cd-best-practices.md`.

| Action | Version | Pinned SHA | Used in |
| :--- | :--- | :--- | :--- |
| `actions/checkout` | v6.1.0 | `d23441a48e516b6c34aea4fa41551a30e30af803` | `.github/workflows/ci.yml` (both jobs) |

Verification record: `git ls-remote https://github.com/actions/checkout.git 'refs/tags/v6*'` returned single-line (lightweight) entries for `v6`, `v6-beta`, `v6.0.0`, `v6.0.1`, `v6.0.2`, and `v6.1.0`, plus an annotated `v6.0.3` with a second line ending in `^{}` (commit `df4cb1c069e1874edd31b4311f1884172cec0e10`). The pinned `v6.1.0` is a lightweight tag, so the advertised SHA is the commit itself: `d23441a48e516b6c34aea4fa41551a30e30af803`; the floating `refs/tags/v6` advertises the same SHA, confirming `v6.1.0` is the newest release on the major line. The previous pin (`v4.2.2` @ `11bd71901bbe5b1630ceea73d27597364c9af683`) targets the deprecated Node.js 20 runtime and was forced onto Node.js 24 by runners; `v6.1.0` targets Node.js 24 natively.

### Verified Image Pins

The base image in `.agent/Dockerfile.aider` is pinned to tag + manifest-list digest.

| Image | Tag | Digest (manifest list) | Used in |
| :--- | :--- | :--- | :--- |
| `paulgauthier/aider-full` | `v0.86.2` | `sha256:ba4d51b3c846b89d0f261f88dd712b9ce62968d3844c73fe2b3353ae65b11ea4` | `.agent/Dockerfile.aider` `FROM` |

Verification record: the Docker Hub tags API for `paulgauthier/aider-full:v0.86.2` reported digest `sha256:ba4d51b3c846b89d0f261f88dd712b9ce62968d3844c73fe2b3353ae65b11ea4`, the manifest-list digest covering all architectures, matching the pinned value. (`docker buildx imagetools inspect <ref>` is the equivalent local command when the buildx plugin is installed.)

### Image-Internal Component Pins

Components baked into `.agent/Dockerfile.aider` beyond the base image, with
the pin nature each follows.

| Component | Pin | Nature | Used in |
| :--- | :--- | :--- | :--- |
| ShellCheck | `v0.10.0` static binary | exact, SHA256-gated per arch (GitHub release download) | `.agent/Dockerfile.aider` Layer D2 |
| actionlint | `1.7.12` static binary | exact, SHA256-gated per arch (GitHub release download) | `.agent/Dockerfile.aider` Layer D2b |
| pytest | `8.3.5` (pip into `/venv`) | exact, matches `.agent/pyproject.toml` | `.agent/Dockerfile.aider` Layer D3 |
| venv `httpx` CLI rename | `py-httpx` | de-shadowing fix (no version) | `.agent/Dockerfile.aider` Layer D4 |
| `sentence-transformers/all-MiniLM-L6-v2` | pre-baked to `/opt/hf-cache` | model name; revision resolves at build | `.agent/Dockerfile.aider` Layer B |
| Node.js | `22.x` via NodeSource apt repo (`node_22.x`) | major line | `.agent/Dockerfile.aider` Layer C |
| `@mermaid-js/mermaid-cli` | `11.17.0` (npm) | exact | `.agent/Dockerfile.aider` Layer D |
| Chromium, `cmark-gfm`, `openssh-client` | Debian bookworm packages | distro-managed | `.agent/Dockerfile.aider` Layer A |

Notes:

- The ShellCheck tarball is checksum-gated before extraction (Layer D2): the per-arch SHA256 ARGs are `x86_64` `6c881ab0698e4e6ea235245f22832860544f17ba386442fe7e9d629f8cbedf87`, `aarch64` `324a7e89de8fa2aed0d0c28f3dab59cf84c6d74264022c00c22af665ed1a09bb`, `armv6hf` `1c89cb51e1412b580d7ba8aac240251ffb0b829788f83d2daa4a82da42d275e4` (verified via `curl … | sha256sum` against the `v0.10.0` release assets). To upgrade: bump `SHELLCHECK_VERSION` and all three ARGs together.
- The actionlint tarball is checksum-gated before extraction (Layer D2b): the per-arch SHA256 ARGs are `amd64` `8aca8db96f1b94770f1b0d72b6dddcb1ebb8123cb3712530b08cc387b349a3d8`, `arm64` `325e971b6ba9bfa504672e29be93c24981eeb1c07576d730e9f7c8805afff0c6`, `armv6` `ae4a0a5227578e66f5d00ee02788d5c64fdae1fa6484ab88ceaeee9359c28fa4` (verified against the release's `actionlint_1.7.12_checksums.txt`). To upgrade: bump `ACTIONLINT_VERSION` and all three ARGs together.
- NodeSource is configured via its signed apt repository (keyring + `sources.list`, Layer C); the remote `setup_22.x` script is no longer piped to a shell.
- The npm `shellcheck` wrapper package is deliberately not used: it downloads the real binary on first run into a root-owned path, which fails with `EACCES` for the non-root runtime user. The official static binary is baked at build time instead, so shellcheck is offline at runtime and executable by every user.
- The embedding model is baked at build time (`HF_HOME=/opt/hf-cache`, made world-readable with `chmod -R a+rX`) so the runtime user loads it offline instead of re-downloading roughly 100 MB on first run.
- Puppeteer is pointed at the system Chromium (`PUPPETEER_SKIP_DOWNLOAD=true`, `PUPPETEER_SKIP_CHROMIUM_DOWNLOAD=true`, `PUPPETEER_EXECUTABLE_PATH=/usr/bin/chromium`), so mermaid-cli renders diagrams without a bundled Chrome download.
- pytest is installed into the base image's `/venv` interpreter at the same version pinned in `.agent/pyproject.toml`, so the container can run the project's test suite exactly like the host.

### Pentest Toolkit Pins

Components baked into `.agent/Dockerfile.aider` Layers D7 and F–H for the
`$code-pentest` workflow (methodology vendored from Strix — see
`.agent/specs/pentest/references/provenance.md`).

| Component | Pin | Nature | Used in |
| :--- | :--- | :--- | :--- |
| nmap | Debian bookworm package (7.93) | distro-managed, lag accepted | Layer F |
| sqlmap | `1.10.10` | exact, PyPI, isolated `/opt/pentest-venv` | Layer H |
| nuclei | `3.11.1` | exact, checksums.txt-gated (GitHub release) | Layer G |
| httpx | `1.12.0` | exact, checksums.txt-gated (GitHub release) | Layer G |
| subfinder | `2.17.0` | exact, checksums.txt-gated (GitHub release) | Layer G |
| katana | `1.8.0` | exact, checksums.txt-gated (GitHub release) | Layer G |
| naabu | `2.6.1` | exact, checksums.txt-gated (GitHub release) | Layer G |
| semgrep | `1.182.1` | exact, PyPI, isolated `/opt/pentest-venv` | Layer H |
| bandit | `1.9.4` | exact, PyPI, isolated `/opt/pentest-venv` | Layer H |
| ffuf | `2.3.0` | exact, checksums.txt-gated (GitHub release) | Layer G2 |
| gitleaks | `8.30.1` | exact, checksums.txt-gated (GitHub release) | Layer G2 |
| ast-grep | `0.51.3` | exact, per-arch SHA256-gated (GitHub release; no checksums.txt published) | Layer G3 |
| arjun | `2.2.7` | exact, PyPI, isolated `/opt/pentest-venv` | Layer H |
| dirsearch | `0.5.0` | exact, PyPI, isolated `/opt/pentest-venv` | Layer H |
| wafw00f | `2.4.2` | exact, PyPI, isolated `/opt/pentest-venv` | Layer H |
| retire | `6.1.1` (npm global) | exact | Layer D7 |
| Strix skills (methodology) | commit `a1ccf777d80e812edf23fc8b82bdc17def6143ac` | vendored + adapted, see provenance (9 of 9 vendored) | `.agent/specs/pentest/references/strix-skills/` |

Notes:

- Layer G verifies every release asset against the release's `checksums.txt` before extraction; to upgrade a tool, bump its version in the `pd_install` call and re-verify.
- Layer H is deliberately isolated from the aider `/venv`: semgrep's dependency tree must never resolve against aider's own pins.
- sqlmap's venv entry point is symlinked into `/usr/local/bin` like semgrep/bandit, so the runtime user resolves the pinned PyPI version on PATH; the bookworm apt package it replaced was frozen at 1.7.2.
- nmap stays distro-managed: bookworm security updates cover it and the version lag vs. nmap.org releases is accepted (recorded below).
- nuclei templates are not baked; they download on first use into the writable `/home/.cache` mount.
- Verification record (2026-10-26): `releases/latest` lookups returned nuclei `3.11.1`, httpx `1.12.0`, subfinder `2.17.0`, katana `1.8.0`, naabu `2.6.1` (GitHub API) and semgrep `1.182.1`, bandit `1.9.4`, sqlmap `1.10.10` (PyPI JSON API; homepage `https://sqlmap.org` confirms the official package); the pins above match. Re-run the same lookups when upgrading any tool.
- sqlmap migration (2026-10-26): moved from Layer F apt (bookworm-frozen 1.7.2) to Layer H pip at `1.10.10`, symlinked into `/usr/local/bin` like semgrep/bandit.
- nmap decision (2026-10-26): bookworm's 7.93 kept; the lag vs. nmap.org releases is accepted in exchange for distro security updates; a pinned nmap.org tarball build was rejected as a heavier new pattern.
- httpx de-shadowing (2026-10-26): the base image's aider venv ships a Python `httpx` console script, and `/venv/bin` precedes `/usr/local/bin` on PATH, so it shadowed the Layer G pd binary (bare `httpx` printed the Python CLI's usage line). Layer D4 renames it to `py-httpx`; aider only imports the httpx library, so the rename is inert outside the toolkit.
- Toolkit expansion (2026-11-22): ffuf/gitleaks baked via the Layer G2 `gh_install` pattern (per-repo asset naming — gitleaks uses `x64`, not `amd64` — and each release's own checksums.txt); arjun/dirsearch/wafw00f joined Layer H after their PyPI provenance was confirmed via each project's Homepage URL; retire joined as Layer D7 (npm, exact-pinned).
- ast-grep bake (2026-11-22): Layer G3, ShellCheck per-arch ARG pattern (ast-grep publishes no checksums.txt — hashes verified by downloading the 0.51.3 gnu zips: x86_64 `22803eb0c5bf83164fb7fd76d4721d355ecf0c8466ef47342c1ec7d80897ca47`, aarch64 `5b44fd68e78744934b359b07badce347d4197ed50b341d50f1f99d056ecedb08`). The zip's second binary `sg` (ast-grep's alternate CLI) is deliberately not installed: Debian's own `sg` (setgid execution, passwd package) lives in /usr/bin and /usr/local/bin precedes it on PATH — the same shadowing class as the venv httpx/playwright CLIs (Layers D4/D6).
- Expansion decisions (2026-11-22): trufflehog skipped (duplicate secret-scanner coverage vs gitleaks at ~4x the compressed size; its live secret-verification egress stays out), trivy skipped (container/OS-package CVE scanning is CI/supply-chain scope, not dynamic pentest; heaviest candidate at 50.3 MiB compressed), jwt_tool deferred (no PyPI package, no setup.py/pyproject — needs a hand-pinned git-tarball pattern), interactsh not baked (no OOB listener anywhere; blind-injection proof falls back to timing differentials and in-band reflection — recorded in the OWASP skill's A01 row).
- Verification record (2026-11-22): `releases/latest` returned ffuf `2.3.0`, gitleaks `8.30.1` (GitHub API); arjun `2.2.7` (home_page `github.com/s0md3v/Arjun`), dirsearch `0.5.0` (project_urls Homepage `github.com/maurosoria/dirsearch`), wafw00f `2.4.2` (project_urls Homepage `github.com/EnableSecurity/wafw00f`) (PyPI JSON API); retire `6.1.1` (npm registry); ast-grep `0.51.3` (GitHub API; no checksums.txt published — per-arch SHA256 verified by downloading the gnu zips, hashes in the ast-grep bake note above). Re-run the same lookups when upgrading.
- Size record (2026-11-22, measured): pre-expansion image `aider-agent:c-8cfe057263614096` 12,083,052,342 B → post-expansion `aider-agent:latest` 12,132,114,368 B; net +49,062,026 B (≈46.8 MiB, ~0.4% of the image). Layer-level (`docker history`): Layer H 421→430 MB (+9 MB — arjun/dirsearch/wafw00f plus their dependency trees), Layer G3 +56.6 MB (the ast-grep binary alone is 56,583,952 B extracted). Layer G2 (ffuf+gitleaks; 12 MiB of compressed release downloads) and Layer D7 (retire; 127 KiB unpacked) were not separately captured. The net is smaller than the measured layer additions, so an offsetting change exists in an unmeasured layer (candidate: Layer B's model revision re-resolving at build — unconfirmed); per-tool decomposition beyond the layers above is not derivable from the net.
- In-container verification record (2026-11-22, `aider-agent:latest`, offline `--network none --user 0`): version output confirmed nmap 7.93, nuclei v3.11.1, subfinder v2.17.0, ffuf 2.3.0, gitleaks 8.30.1, ast-grep 0.51.3, semgrep 1.182.1, bandit 1.9.4, sqlmap `1.10.10#pip` (the suffix is sqlmap's own pip-install marker), dirsearch v0.5.0, retire 6.1.1, arjun 2.2.7 and wafw00f 2.4.2 (venv package metadata). httpx and naabu printed their pd banners — the binaries resolve and the shadowing signature (a Python usage line) is absent — with the version line outside the captured window; katana produced no output on `-version` in two sweeps. Those three are version-proven by the build's checksum gate (pd_install verifies each pinned asset against the release's checksums.txt; a mismatch fails the build), not by runtime output.

Release-currency refresh procedure — policy: every toolkit pin tracks
the current stable release at update time, never a stale one. Run this
whenever a pin is suspected stale (resume anchor:
`docs/workflow_state.md`):

1. Re-verify the fifteen pins — GitHub `releases/latest` for
   nuclei/httpx/subfinder/katana/naabu/ffuf/gitleaks/ast-grep, PyPI JSON
   for semgrep/bandit/sqlmap/arjun/dirsearch/wafw00f, npm registry for
   retire (the lookups in the verification records above). Bump any
   that moved in `.agent/Dockerfile.aider` (Layer G `pd_install` calls,
   Layer G2 `gh_install` calls, Layer G3 ARGs, Layer D7 npm pin, Layer H
   pip pins) and the table above together.
   Gotcha: `httpx -version` prints a bare version with no "version"
   keyword, so the per-tool check must not grep for it; if it prints a
   usage line instead, the venv's Python httpx CLI is shadowing the pd
   binary again — re-check the Layer D4 rename.
   Gotcha: `katana -version` produced no output in this image (two
   sweeps, 2026-11-22) and httpx/naabu printed only their banners in a
   5-line window — a missing binary prints "command not found", so
   silence or a banner is not a missing tool; the pd tools' versions
   are proven by the build's checksum gate (a mismatch fails the
   build).
   Gotcha: ast-grep publishes no checksums.txt — an upgrade re-hashes
   both release zips into the Layer G3 ARGs; never carry the old hashes
   over.
   Gotcha: `./.agent/start.sh` is a launch script, not a build-only
   command — run it from the host terminal only. Through aider it still
   completes the build, then launches and attaches to the new container
   and blocks until Ctrl-C (verified 2026-11-22); the launcher's own
   warning says it must run on the host, where it also performs
   stale-container cleanup. A Ctrl-C there is not a build failure: the
   failure-tail grep finds no error markers after SIGINT — check
   `docker images` for the new size before re-running anything.
   Gotcha: the launcher's built image is `aider-agent:latest` (plus a
   content tag `aider-agent:c-<hash>`), not
   `paulgauthier/aider-full:latest` — the latter is the un-customized
   base image (verified 2026-11-22: a per-tool version sweep against it
   reported every tool missing). All in-container verification —
   per-tool checks, size checks — targets `aider-agent:latest`.
   Gotcha: bare `docker run` against the built image fails with
   "unable to find user aider: no matching entries in passwd file" —
   the image's USER config names a user absent from /etc/passwd
   (verified 2026-11-22); the launcher masks this by always passing
   `--user <host-uid>`. Manual in-container checks must pass an
   explicit `--user` (e.g., `--user 0` for read-only version sweeps).
2. nmap (bookworm 7.93): keep the distro version and confirm the
   accepted-lag note above still stands (recommended), or build a
   pinned nmap.org release tarball (heavier; new build pattern) —
   decide per refresh.
3. Verify: `python3 -m pytest tests/test_s4_2_step1.py
   tests/test_audit_pentest_toolkit.py`; rebuild via
   `./.agent/start.sh` from the host; re-run the `$code-pentest`
   [STEP 3] probe and the per-tool version check.

### Testing Tooling Pins

Components baked into `.agent/Dockerfile.aider` for the browser-based
testing skills (`$testing-component-test` / `$testing-e2e-test`), per the
scope decision recorded under "Testing Tooling Pre-Provisioning Decision"
below.

| Component | Pin | Nature | Used in |
| :--- | :--- | :--- | :--- |
| `@playwright/test` | `1.65.1` (npm global) | exact, no caret; browser download skipped at install time only | `.agent/Dockerfile.aider` Layer D5 |
| Node.js | `22.x` (reused, Layer C) | major line via NodeSource apt repo — recorded in "Image-Internal Component Pins" | `.agent/Dockerfile.aider` Layer C |
| Chromium (system) | Debian bookworm package (reused, Layer A) | distro-managed — recorded in "Image-Internal Component Pins" | `.agent/Dockerfile.aider` Layer A |

Notes:

- `@playwright/test` is exact-pinned (no caret), mirroring the mermaid-cli pattern (Layer D): a floating `^1.65.1` would auto-pull any future 1.x on the next rebuild; upgrades are manual.
- `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1` is scoped to the Layer D5 install step (inline, not ENV), so runtime behavior is unchanged; test launches target the system Chromium (`/usr/bin/chromium`) via Playwright's `executablePath` launch option, and no bundled-browser download happens at first use.
- De-shadowing (Layer D6): the base image's aider venv ships a Python `playwright` console script at `/venv/bin/playwright`, and `/venv/bin` precedes `/usr/bin` on PATH, so it would shadow the pinned npm CLI exactly as the venv `httpx` CLI shadowed the pd binary (Layer D4). Layer D6 renames it to `py-playwright`; aider only imports the playwright library, never its CLI. A missing script fails the build deliberately (fail-closed).
- Verification record (2026-11-19, commit f748eec): in-container checks confirmed `@playwright/test` `1.65.1`, the npm CLI resolving at `/usr/bin/playwright`, the venv CLI renamed to `py-playwright`, and an offline test run against the system Chromium passing (1 passed, no download).
- To upgrade: bump the Layer D5 pin in `.agent/Dockerfile.aider`, re-record it in the table above, rebuild via `./.agent/start.sh`, and re-run the in-container checks (npm CLI resolution, `py-playwright` rename, offline system-Chromium launch).

### Testing Tooling Pre-Provisioning Decision

Decision (2026-11-19): the assistant image pre-provisions the shared
browser-testing toolchain out of the box; per-project test packages stay
with the dependency workflow.

- Out of the box: Playwright, pre-provisioned in `.agent/Dockerfile.aider` and reusing the already-baked Node.js 22.x (Layer C) and system Chromium (Layer A) — no new base image and no bundled-browser download at first use. This serves the browser-based testing skills (`$testing-component-test` / `$testing-e2e-test`).
- Per-project: project-specific test packages, plugins, and browsers are detected from the consumer project's dependency definition file and routed through `$code-dependency-management`; they are not baked.
- pytest `8.3.5` (Layer D3) stays scoped to this repository's own test suite; it is not advertised as consumer-project test tooling.
- Detection amendment (2026-11-29): when a consumer project declares no browser-testing tooling, both gates (`$testing-component-test` / `$testing-e2e-test`) fall back to the baked-in `@playwright/test` (Layer D5 exact pin — never described as "latest") and create the project-level Playwright config at gate time (system Chromium via `executablePath`); the add-or-defer / dependency-management branch applies only when the baked-in runner is genuinely unavailable. The skill files cite Layer D5 by location, not by version — the Dockerfile pin and the table above stay the single source of truth, so a Layer D5 pin upgrade requires no skill-file edits.

Reasoning baseline: the boundary follows the established pattern — shared
tooling that every consumer project needs is baked into the environment
(like the pentest toolkit), while anything project-specific is resolved at
runtime through dependency management. Future scope changes compare against
this record.

### Verified Host Runtime Pin

The host runtime that executes the launcher `.agent/launcher.py` is pinned to an exact version.

| Component | Version | Verification command | Used in |
| :--- | :--- | :--- | :--- |
| Python (host) | `3.12.12` | `python3 --version` | `.agent/launcher.py` launcher execution |

Verification record: `python3 --version` on the development host used to build and test this project reported `Python 3.12.12`. The launcher uses only the Python standard library, so no additional host runtime packages require pinning.

The assistant package declares `requires-python = ">=3.12"` in `.agent/pyproject.toml`. The floor reflects what the project actually verifies: development and testing run exclusively against the pinned host runtime `3.12.12`, and the launcher is standard-library-only, so no dependency forces a lower bound. A lower floor (for example `>=3.8`) would claim compatibility the project does not test. The minimum stays within the host pin: `3.12` is not greater than `3.12.12`.
