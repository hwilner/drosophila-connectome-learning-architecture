#!/usr/bin/env python3
"""Check tracked text and paths against this repository's public release boundary.

The scanner reads only the paths Git reports as tracked and the text of those
tracked files. Every tracked file whose extension marks it as text is read, so a
workflow, configuration, or shell file cannot carry a marker unnoticed. The
owner-approved exemptions narrow that scope, and each is narrower than the rule
it exempts:

- ``docs/figures/`` is skipped entirely, because it holds the generated
  illustrations the public documentation links.
- ``docs/INTRODUCTION.md`` and ``docs/EXTENDED_INTRODUCTION.md`` are exempt from
  the external-URL rule only, because they carry the verified reference list.
  Every other rule still applies to them.
- ``tests/test_check_public_release_boundary.py`` is exempt from the
  protected-location rule only, because a test for that rule has to spell out
  the protected directory names to prove they are detected.

The exemptions are listed in ``docs/RELEASE_BOUNDARY.md`` so that a reviewer can
tell which files the guard deliberately does not check.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from typing import Iterable


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_PATH_PARTS = frozenset(
    {
        "access_logs",
        "archives",
        "artifacts",
        "cache",
        "caches",
        "data",
        "downloads",
        "external",
        "external_docs",
        "figures",
        "notebooks",
        "outputs",
        "reports",
        "results",
        "source_material",
        "source_metadata",
    }
)
FORBIDDEN_SUFFIXES = frozenset(
    {
        ".7z",
        ".bz2",
        ".csv",
        ".feather",
        ".gif",
        ".gz",
        ".h5",
        ".hdf5",
        ".ipynb",
        ".jpeg",
        ".jpg",
        ".json",
        ".jsonl",
        ".npy",
        ".npz",
        ".parquet",
        ".pdf",
        ".pkl",
        ".pickle",
        ".png",
        ".rar",
        ".svg",
        ".tar",
        ".tif",
        ".tiff",
        ".tsv",
        ".xz",
        ".zip",
    }
)
TEXT_MARKERS = {
    "external URL": re.compile(r"https?" + r"://", re.IGNORECASE),
    "personal email": re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"),
    "result field": re.compile(
        r"\b(?:observed" + r"_count|null" + r"_counts|null" + r"_mean|p" + r"_value|effect" + r"_size|result" + r"_table)\b",
        re.IGNORECASE,
    ),
}
# A protected location is a directory used as a path segment (``data/run.csv``) or
# written as a quoted literal (``open("data")``). The rule deliberately does not match
# bare prose mentions of the same words: the repository's own scope vocabulary
# ("data-free tests", "repository data, result, figure, download, or archive paths")
# is required by CONTRIBUTING.md and must not block a compliant contribution.
PROTECTED_TEST_PATH = re.compile(
    r"(?:data|results|figures|outputs|downloads|archives)(?![-\w])(?=[/\\]|[\"'])"
)
TEXT_SUFFIXES = frozenset(
    {
        ".cfg",
        ".ini",
        ".md",
        ".py",
        ".rst",
        ".sh",
        ".toml",
        ".txt",
        ".yaml",
        ".yml",
    }
)
# Owner-approved exemption, scoped to the protected-test-path rule only: a test for that
# rule has to spell out the protected directory names to prove they are detected. Every
# other rule, and the whole of every other tracked file, is still enforced.
SCANNER_TEST_PATH = Path("tests/test_check_public_release_boundary.py")
# Owner-approved exemption, scoped to the external-URL rule only: both introduction
# documents carry the verified reference list, whose links are provenance rather than
# an accidental external reference. Every other rule still applies to them, so a
# personal-email pattern or a result-field marker in either file is still reported.
URL_EXEMPT_PATHS = frozenset(
    {Path("docs/INTRODUCTION.md"), Path("docs/EXTENDED_INTRODUCTION.md")}
)
# Owner-approved exemption for the generated illustrations the public documentation
# links. The whole directory is skipped, so it holds images and nothing else.
FIGURE_DIRECTORY_PREFIX = ("docs", "figures")


def is_scanned_text(relative_path: Path) -> bool:
    """Report whether a tracked path is read as text by the scanner.

    Args:
        relative_path: Repository-relative path of a tracked file.

    Returns:
        True when the file's extension marks it as text, and also when the file has
        no extension at all, because a name such as ``LICENSE`` or ``Makefile``
        carries text just as much as a ``.md`` file does.
    """
    suffix = relative_path.suffix.lower()
    return suffix in TEXT_SUFFIXES or not suffix


def tracked_paths(repository_root: Path) -> list[Path]:
    """Return repository-relative paths reported by Git.

    Args:
        repository_root: Directory from which Git should report tracked paths.

    Returns:
        Sorted paths that Git currently tracks.

    Raises:
        RuntimeError: If the directory is not a Git working tree or Git cannot list paths.
    """
    completed = subprocess.run(
        ["git", "-C", str(repository_root), "ls-files", "-z"],
        check=False,
        capture_output=True,
    )
    if completed.returncode != 0:
        message = completed.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(message or "Git could not list tracked paths")
    return sorted(Path(item) for item in completed.stdout.decode("utf-8").split("\0") if item)


def find_violations(repository_root: Path, paths: Iterable[Path]) -> list[str]:
    """Find boundary violations in tracked paths and tracked text files only.

    Args:
        repository_root: Root used to resolve the supplied repository-relative paths.
        paths: Paths obtained from Git's tracked-file listing.

    Returns:
        Human-readable violations in the order of the supplied paths.
    """
    violations: list[str] = []
    for relative_path in paths:
        parts = set(relative_path.parts)
        if relative_path.parts[:2] == FIGURE_DIRECTORY_PREFIX:
            # Owner-approved exemption: generated illustrations in docs/figures/.
            continue
        if parts & FORBIDDEN_PATH_PARTS:
            violations.append(f"{relative_path}: prohibited tracked path category")
        if relative_path.suffix.lower() in FORBIDDEN_SUFFIXES:
            violations.append(f"{relative_path}: prohibited tracked file suffix")
        if not is_scanned_text(relative_path):
            continue
        try:
            text = (repository_root / relative_path).read_text(encoding="utf-8", errors="replace")
        except OSError as error:
            # A tracked file that cannot be read was not checked, so reporting success
            # would claim a coverage the scan does not have.
            violations.append(f"{relative_path}: tracked file could not be read ({error})")
            continue
        markers = TEXT_MARKERS
        if relative_path in URL_EXEMPT_PATHS:
            # Owner-approved exemption: the verified reference list. Only the
            # external-URL rule is waived for these documents.
            markers = {
                description: pattern
                for description, pattern in TEXT_MARKERS.items()
                if description != "external URL"
            }
        for description, pattern in markers.items():
            if pattern.search(text):
                violations.append(f"{relative_path}: {description} marker")
        if (
            relative_path.parts
            and relative_path.parts[0] == "tests"
            and relative_path != SCANNER_TEST_PATH
            and PROTECTED_TEST_PATH.search(text)
        ):
            violations.append(f"{relative_path}: test references a protected repository location")
    return violations


def exempted_paths(paths: Iterable[Path]) -> list[Path]:
    """List the tracked paths that a documented exemption narrows or skips.

    Args:
        paths: Paths obtained from Git's tracked-file listing.

    Returns:
        Paths that an exemption applies to, in the order they were supplied.
    """
    return [
        path
        for path in paths
        if path.parts[:2] == FIGURE_DIRECTORY_PREFIX or path in URL_EXEMPT_PATHS
    ]


def main() -> int:
    """Run the tracked-file boundary check and return a process status.

    Returns:
        Zero when no violations are found; otherwise a nonzero process status.
    """
    try:
        paths = tracked_paths(REPOSITORY_ROOT)
    except RuntimeError as error:
        print(f"Boundary check requires a Git working tree: {error}", file=sys.stderr)
        return 2
    violations = find_violations(REPOSITORY_ROOT, paths)
    if violations:
        print("Public release boundary violations:", file=sys.stderr)
        for violation in violations:
            print(f"- {violation}", file=sys.stderr)
        return 1
    exempted = exempted_paths(paths)
    print(
        f"Public release boundary check passed for {len(paths)} tracked paths "
        f"({len(exempted)} under a documented exemption)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
