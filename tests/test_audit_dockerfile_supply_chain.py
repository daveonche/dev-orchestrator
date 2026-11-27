"""Reproducer tests for the Dockerfile.aider supply-chain audit findings.

Each test asserts the *secure* behavior; all four fail against the pre-fix
Dockerfile (remote script piped to bash, unverified ShellCheck tarball,
floating mermaid-cli range, unverified actionlint tarball) and pass once
the fixes are applied.
"""

import re
from pathlib import Path

DOCKERFILE = Path(__file__).resolve().parents[1] / ".agent" / "Dockerfile.aider"

SHELLCHECK_DIGESTS = (
    "6c881ab0698e4e6ea235245f22832860544f17ba386442fe7e9d629f8cbedf87",  # x86_64
    "324a7e89de8fa2aed0d0c28f3dab59cf84c6d74264022c00c22af665ed1a09bb",  # aarch64
    "1c89cb51e1412b580d7ba8aac240251ffb0b829788f83d2daa4a82da42d275e4",  # armv6hf
)

ACTIONLINT_DIGESTS = (
    "8aca8db96f1b94770f1b0d72b6dddcb1ebb8123cb3712530b08cc387b349a3d8",  # amd64
    "325e971b6ba9bfa504672e29be93c24981eeb1c07576d730e9f7c8805afff0c6",  # arm64
    "ae4a0a5227578e66f5d00ee02788d5c64fdae1fa6484ab88ceaeee9359c28fa4",  # armv6
)


def _dockerfile_text() -> str:
    return DOCKERFILE.read_text(encoding="utf-8")


def test_finding1_no_remote_script_piped_to_shell():
    text = _dockerfile_text()
    assert (
        re.search(r"curl\s+-fsSL\s+\S+\s*\|\s*(ba)?sh\b", text) is None
    ), "remote script piped into a root shell (NodeSource setup_22.x)"
    assert "setup_22.x" not in text
    assert "nodesource.gpg" in text, "NodeSource must come from its signed apt repo"


def test_finding2_shellcheck_tarball_checksum_gated():
    text = _dockerfile_text()
    for arch in ("X86_64", "AARCH64", "ARMV6HF"):
        assert f"ARG SHELLCHECK_SHA256_{arch}=" in text
    for digest in SHELLCHECK_DIGESTS:
        assert digest in text
    # Flag-tolerant: the curl line may carry options (e.g. --retry) between
    # -fsSL and the URL; match on the URL, not the full literal command.
    match = re.search(r'curl -fsSL.*"https://github\.com/koalaman/shellcheck', text)
    download = match.start() if match else -1
    verify = text.find("sha256sum -c -")
    extract = text.find("tar -xJf /tmp/shellcheck.tar.xz")
    assert -1 not in (download, verify, extract), "download/verify/extract step missing"
    assert (
        download < verify < extract
    ), "checksum gate must run after the download and before extraction"


def test_finding3_mermaid_cli_exact_pinned():
    text = _dockerfile_text()
    assert "@mermaid-js/mermaid-cli@11.17.0" in text, "mermaid-cli must be exact-pinned"
    assert "@mermaid-js/mermaid-cli@^" not in text, "floating caret range must go"


def test_finding4_actionlint_tarball_checksum_gated():
    text = _dockerfile_text()
    assert "ARG ACTIONLINT_VERSION=1.7.12" in text, "actionlint must be exact-pinned"
    for arch in ("AMD64", "ARM64", "ARMV6"):
        match = re.search(rf"ARG ACTIONLINT_SHA256_{arch}=(\S+)", text)
        assert match is not None, f"missing per-arch ARG ACTIONLINT_SHA256_{arch}"
        assert match.group(1) in ACTIONLINT_DIGESTS, (
            f"ACTIONLINT_SHA256_{arch} must match a v1.7.12 checksums.txt digest"
        )
    # Flag-tolerant: same rationale as the shellcheck finder above.
    match = re.search(
        r'curl -fsSL.*"https://github\.com/rhysd/actionlint/releases/download', text
    )
    download = match.start() if match else -1
    verify = text.find("sha256sum -c -", download)
    extract = text.find("tar -xzf /tmp/actionlint.tar.gz")
    assert -1 not in (download, verify, extract), "download/verify/extract step missing"
    assert (
        download < verify < extract
    ), "checksum gate must run after the download and before extraction"
