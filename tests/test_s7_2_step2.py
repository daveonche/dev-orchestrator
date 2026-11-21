"""S7.2 step 2: REQ-5 alignment in docs/requirements/core_requirements.md.

Maps to the S7.2 step 2 Must Support items: REQ-5's wording names the
shipped launch entry point (./.agent/start.sh), and no reference to the
removed root launch script (agent.sh) remains anywhere in the file.
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
REQUIREMENTS = PROJECT_ROOT / "docs" / "requirements" / "core_requirements.md"

ENTRY_POINT = "./.agent/start.sh"
REMOVED_SCRIPT = "agent.sh"


def _req5_line() -> str:
    """Return the REQ-5 bullet line from the requirements document."""
    matches = [
        line
        for line in REQUIREMENTS.read_text(encoding="utf-8").splitlines()
        if line.startswith("- REQ-5:")
    ]
    assert matches, "REQ-5 bullet not found in core_requirements.md"
    return matches[0]


def test_req5_names_the_shipped_entry_point():
    """REQ-5's wording names ./.agent/start.sh as the launch entry point."""
    assert ENTRY_POINT in _req5_line()


def test_no_removed_root_script_reference_remains():
    """No occurrence of agent.sh remains in the requirements document."""
    text = REQUIREMENTS.read_text(encoding="utf-8")
    assert REMOVED_SCRIPT not in text
