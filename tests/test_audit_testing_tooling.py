"""Audit assertions for the pre-provisioned testing tooling.

Mirrors the audit pattern of tests/test_audit_pentest_toolkit.py: each
check is focused on a single component or consistency rule and asserts
the *pinned* behavior. The suite verifies that the baked tooling (Layers
D5/D6 of .agent/Dockerfile.aider) matches the pins recorded in
docs/tech_stack.md ("Testing Tooling Pins") and fails on drift between
the image definition and the recorded documentation.
"""

import re
from pathlib import Path

DOCKERFILE = Path(__file__).resolve().parents[1] / ".agent" / "Dockerfile.aider"

TECH_STACK = Path(__file__).resolve().parents[1] / "docs" / "tech_stack.md"

PLAYWRIGHT_PIN = "1.65.1"


def _dockerfile_text() -> str:
    return DOCKERFILE.read_text(encoding="utf-8")


def _tech_stack_text() -> str:
    return TECH_STACK.read_text(encoding="utf-8")


def _layer_slice(text: str, start_marker: str, end_marker: str) -> str:
    start = text.find(start_marker)
    end = text.find(end_marker)
    assert -1 not in (start, end), (
        f"layer marker missing: {start_marker!r} or {end_marker!r}"
    )
    assert start < end, f"layer markers out of order: {start_marker!r}, {end_marker!r}"
    return text[start:end]


def test_layer_d5_installs_playwright_exact_pinned() -> None:
    text = _dockerfile_text()
    assert f"@playwright/test@{PLAYWRIGHT_PIN}" in text, (
        f"Layer D5 must install @playwright/test at pinned version {PLAYWRIGHT_PIN}"
    )
    assert "@playwright/test@^" not in text, "floating caret range must go"


def test_layer_d5_browser_download_skip_is_scoped_to_the_install_step() -> None:
    text = _dockerfile_text()
    env_block = text[: text.find("# ---- Layer A")]
    assert "PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD" not in env_block, (
        "the skip flag must not be a global ENV"
    )
    layer_d5 = _layer_slice(text, "# ---- Layer D5", "# ---- Layer D6")
    assert "PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1" in layer_d5, (
        "Layer D5 must set the skip flag inline on its install RUN"
    )


def test_layer_d6_deshadows_the_venv_playwright_cli() -> None:
    text = _dockerfile_text()
    assert "RUN mv /venv/bin/playwright /venv/bin/py-playwright" in text, (
        "Layer D6 must rename the venv playwright CLI so the npm CLI resolves"
    )


def test_nodejs_and_chromium_are_reused_not_reinstalled() -> None:
    text = _dockerfile_text()
    layer_a = _layer_slice(text, "# ---- Layer A", "# ---- Layer B")
    layer_c = _layer_slice(text, "# ---- Layer C", "# ---- Layer D")
    assert "chromium \\" in layer_a, "Layer A must keep the system chromium package"
    assert "node_22.x" in layer_c, "Layer C must keep the NodeSource node_22.x repo"


def test_no_new_base_image_is_introduced() -> None:
    text = _dockerfile_text()
    from_lines = [line for line in text.splitlines() if line.startswith("FROM ")]
    assert len(from_lines) == 1, "the image must keep a single base image"
    assert from_lines[0].startswith(
        "FROM paulgauthier/aider-full:v0.86.2@sha256:"
    ), "the base image must stay the recorded aider-full digest pin"


def test_tech_stack_records_the_playwright_pin() -> None:
    text = _tech_stack_text()
    assert "### Testing Tooling Pins" in text, "the pins section must exist"
    assert f"| `@playwright/test` | `{PLAYWRIGHT_PIN}`" in text, (
        f"docs/tech_stack.md must record @playwright/test pinned at {PLAYWRIGHT_PIN}"
    )


def test_tech_stack_records_the_pin_nature() -> None:
    text = _tech_stack_text()
    assert "exact, no caret" in text, "the pin nature must be recorded"


def test_docs_pin_matches_dockerfile_pin() -> None:
    """Drift check: the image definition and the recorded pin must agree."""
    dockerfile = _dockerfile_text()
    docs = _tech_stack_text()
    dockerfile_match = re.search(r"@playwright/test@(\d+\.\d+\.\d+)", dockerfile)
    assert dockerfile_match is not None, (
        "Layer D5 must pin @playwright/test to an exact version"
    )
    docs_match = re.search(r"\| `@playwright/test` \| `(\d+\.\d+\.\d+)`", docs)
    assert docs_match is not None, (
        "docs/tech_stack.md Testing Tooling Pins must record the @playwright/test pin"
    )
    assert dockerfile_match.group(1) == docs_match.group(1), (
        f"drift: Dockerfile pins {dockerfile_match.group(1)} but docs/tech_stack.md "
        f"records {docs_match.group(1)}"
    )


def test_tech_stack_records_the_scope_decision() -> None:
    text = _tech_stack_text()
    assert "### Testing Tooling Pre-Provisioning Decision" in text, (
        "the scope decision must stay recorded"
    )
    assert "Out of the box: Playwright" in text
    assert "Per-project: project-specific test packages" in text
