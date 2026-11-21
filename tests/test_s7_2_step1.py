"""S7.2 step 1: launcher module naming in docs/tech_stack.md.

Maps to the S7.2 step 1 Must Support items: the Launch Runtime,
Version Lock Rationale, and Verified Host Runtime Pin sections name
the launcher by its current shipped name (.agent/launcher.py), and no
occurrence of the previous module name (.agent/ai_assistant.py)
remains anywhere in the file.
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
TECH_STACK = PROJECT_ROOT / "docs" / "tech_stack.md"

LAUNCHER = ".agent/launcher.py"
PREVIOUS = ".agent/ai_assistant.py"


def _section(text: str, heading: str) -> str:
    """Return the section under `heading` up to the next heading line."""
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.strip() == heading)
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].startswith("#")),
        len(lines),
    )
    return "\n".join(lines[start:end])


def test_launch_runtime_names_the_shipped_launcher():
    """The Launch Runtime section names .agent/launcher.py."""
    section = _section(
        TECH_STACK.read_text(encoding="utf-8"), "### Launch Runtime"
    )
    assert LAUNCHER in section


def test_version_lock_rationale_names_the_shipped_launcher():
    """The Version Lock Rationale section names .agent/launcher.py."""
    section = _section(
        TECH_STACK.read_text(encoding="utf-8"), "## Version Lock Rationale"
    )
    assert LAUNCHER in section


def test_verified_host_runtime_pin_names_the_shipped_launcher():
    """The Verified Host Runtime Pin prose and pin table name .agent/launcher.py."""
    section = _section(
        TECH_STACK.read_text(encoding="utf-8"), "### Verified Host Runtime Pin"
    )
    prose = "\n".join(
        line for line in section.splitlines() if not line.startswith("|")
    )
    table = "\n".join(
        line for line in section.splitlines() if line.startswith("|")
    )
    assert LAUNCHER in prose
    assert LAUNCHER in table


def test_no_previous_module_name_remains():
    """No occurrence of .agent/ai_assistant.py remains in docs/tech_stack.md."""
    text = TECH_STACK.read_text(encoding="utf-8")
    assert PREVIOUS not in text
