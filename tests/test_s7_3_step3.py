"""S7.3 step 3 verification: markdown conventions for the Sprint 7 section.

Documentation-conventions suite: reads docs/implementation_status.md
directly and asserts the conventions the existing document-wide suites
(test_s3_3_step3.py, test_s4_4_step3.py) do not cover — balanced inline
code spans and balanced backtick code fences — over the Sprint 7 section
this story added. Pattern follows tests/test_s5_2_step3.py; the Priority
Order section stays covered by that suite, so it is not duplicated here.
"""

from __future__ import annotations

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

STATUS_DOC = PROJECT_ROOT / "docs" / "implementation_status.md"

SECTION_HEADING = "Sprint 7"


def _status_text() -> str:
    """Return the implementation status document's full text."""
    return STATUS_DOC.read_text(encoding="utf-8")


def _heading_span(text: str, heading: str) -> tuple[int, int]:
    """Return the (start, end) line indices of the named section: from
    its heading line to the next heading of the same or higher level.

    Raises AssertionError when the heading is absent, so a missing
    section fails loudly instead of returning an empty slice.
    """
    lines = text.splitlines()
    start = None
    level = 0
    for index, line in enumerate(lines):
        if line.startswith("#") and line.lstrip("#").strip() == heading:
            start = index
            level = len(line) - len(line.lstrip("#"))
            break
    assert start is not None, f"heading not found: {heading!r}"
    end = len(lines)
    for index in range(start + 1, len(lines)):
        line = lines[index]
        if line.startswith("#"):
            other = len(line) - len(line.lstrip("#"))
            if other <= level:
                end = index
                break
    return start, end


def _sprint7_section() -> list[str]:
    """The Sprint 7 section's lines."""
    text = _status_text()
    start, end = _heading_span(text, SECTION_HEADING)
    return text.splitlines()[start:end]


def test_sprint7_section_has_balanced_inline_code_spans():
    """Every line in the Sprint 7 section carries balanced inline code
    spans — an even backtick count per line."""
    for offset, line in enumerate(_sprint7_section()):
        assert line.count("`") % 2 == 0, (
            f"unbalanced inline code spans on line {offset + 1}: {line!r}"
        )


def test_sprint7_section_has_balanced_code_fences():
    """Code fences in the Sprint 7 section are balanced: backtick fences
    occur only in even counts and no tilde fences appear."""
    fence_count = 0
    for offset, line in enumerate(_sprint7_section()):
        stripped = line.lstrip()
        assert not stripped.startswith("~~~"), (
            f"tilde fence on line {offset + 1}: {line!r}"
        )
        if stripped.startswith("```"):
            fence_count += 1
    assert fence_count % 2 == 0, (
        f"unbalanced code fences ({fence_count} fence lines)"
    )
