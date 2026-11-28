"""Synthetic tests for the public release boundary scanner.

The scanner previously had no test coverage, and its protected-location rule matched
bare prose mentions of the protected directory names. That produced a false positive on
the vocabulary CONTRIBUTING.md requires contributors to use, so these tests pin both the
genuine detections and the prose exclusions.
"""

from pathlib import Path

from check_public_release_boundary import (
    FORBIDDEN_PATH_PARTS,
    FORBIDDEN_SUFFIXES,
    PROTECTED_TEST_PATH,
    URL_EXEMPT_PATHS,
    find_violations,
    is_scanned_text,
)

# Path-like strings are assembled from fragments so that this test file does not itself
# trip the protected-location rule it exercises when the scanner reviews the tests tree.
_DATA = "da" + "ta"
_RESULTS = "res" + "ults"
_OUTPUTS = "out" + "puts"
# The same trick keeps this file free of a literal personal-email pattern, which the
# scanner applies to every tracked text file including this one.
_CONTACT = "maintainer" + "@" + "example.org"
# The external-URL rule applies to this file as well, so the reference link is
# assembled from fragments for the same reason.
_REFERENCE = "https" + "://doi.org/10.1000/example"


def test_protected_rule_matches_quoted_and_relative_locations() -> None:
    """Detect a protected directory used as a path segment or quoted literal."""
    detected = [
        f'open("{_DATA}/run.csv")',
        f"Path('{_RESULTS}')",
        f'x = "../{_OUTPUTS}/plot"',
        f'"{_DATA}"',
        f'"a/b/{_DATA}/c"',
    ]
    assert all(PROTECTED_TEST_PATH.search(text) for text in detected)


def test_protected_rule_ignores_repository_scope_vocabulary() -> None:
    """Ignore prose and hyphenated uses of the same words in synthetic test text."""
    ignored = [
        "data-free",
        "Add or update data-free tests for retained behaviour.",
        '"""Synthetic, data-free fixture."""',
        "Tests must use synthetic, in-memory fixtures",
        "metadata",
        "database",
        "the data",
        "DATA_FREE",
    ]
    assert not any(PROTECTED_TEST_PATH.search(text) for text in ignored)


def test_find_violations_flags_prohibited_paths_and_suffixes() -> None:
    """Report a tracked path whose directory or suffix is prohibited.

    Both fixtures use a non-text suffix so the check resolves on the path and suffix
    rules alone, without any file being opened.
    """
    root = Path(__file__).resolve().parents[1]
    violations = find_violations(root, [Path(f"{_DATA}/run.csv"), Path(f"{_RESULTS}/note.pkl")])
    assert any("prohibited tracked path category" in item for item in violations)
    assert any("prohibited tracked file suffix" in item for item in violations)


def test_find_violations_exempts_owner_approved_figure_directory() -> None:
    """Skip the owner-approved generated-illustration directory entirely."""
    root = Path(__file__).resolve().parents[1]
    exempt = Path("docs/figures/01-concept-schematic.png")
    assert exempt.parts[:2] == ("docs", "figures")
    assert find_violations(root, [exempt]) == []


def test_forbidden_sets_cover_the_documented_categories() -> None:
    """Keep the guardrail tables aligned with the documented boundary."""
    assert {"data", "results", "figures", "outputs", "downloads", "archives"} <= FORBIDDEN_PATH_PARTS
    assert {".csv", ".json", ".png", ".ipynb", ".pdf"} <= FORBIDDEN_SUFFIXES


def test_introduction_exemption_keeps_the_other_rules_active(tmp_path: Path) -> None:
    """Report a personal-email pattern in the introduction even though URLs are exempt.

    The introduction carries the verified reference list, so the external-URL rule
    has to stay waived for it. Every other rule must still apply, otherwise a
    contact address in that file would pass the scan unnoticed.
    """
    introduction = tmp_path / "docs" / "INTRODUCTION.md"
    introduction.parent.mkdir(parents=True)
    introduction.write_text(f"Contact the maintainer at {_CONTACT}.\n", encoding="utf-8")
    violations = find_violations(tmp_path, [Path("docs/INTRODUCTION.md")])
    assert any("personal email" in item for item in violations)


def test_introduction_exemption_still_allows_the_reference_list(tmp_path: Path) -> None:
    """Keep the verified reference list exempt from the external-URL rule.

    The owner-approved exemption for the introduction documents covers the
    external-URL rule only, so a reference link must not be reported while every
    other rule stays in force.
    """
    introduction = tmp_path / "docs" / "INTRODUCTION.md"
    introduction.parent.mkdir(parents=True)
    introduction.write_text(f"[1]: {_REFERENCE}\n", encoding="utf-8")
    assert find_violations(tmp_path, [Path("docs/INTRODUCTION.md")]) == []


def test_workflow_files_are_scanned_for_markers(tmp_path: Path) -> None:
    """Scan a tracked workflow file for the text markers.

    The scanned extensions used to cover documentation and Python only, so a
    tracked workflow file escaped every text rule.
    """
    workflow = tmp_path / ".github" / "workflows" / "ci.yml"
    workflow.parent.mkdir(parents=True)
    workflow.write_text(
        f"name: checks\njobs:\n  test:\n    steps:\n      - env:\n          CONTACT: {_CONTACT}\n",
        encoding="utf-8",
    )
    violations = find_violations(tmp_path, [Path(".github/workflows/ci.yml")])
    assert any("personal email" in item for item in violations)


def test_clean_workflow_file_passes_the_boundary_check(tmp_path: Path) -> None:
    """Accept a workflow file that carries no marker."""
    workflow = tmp_path / ".github" / "workflows" / "ci.yml"
    workflow.parent.mkdir(parents=True)
    workflow.write_text(
        "name: checks\njobs:\n  test:\n    steps:\n      - uses: actions/checkout@v7\n",
        encoding="utf-8",
    )
    assert find_violations(tmp_path, [Path(".github/workflows/ci.yml")]) == []


def test_extensionless_files_are_scanned_for_markers(tmp_path: Path) -> None:
    """Scan a tracked file that has no extension for the text markers.

    A name such as ``LICENSE`` carries text just as much as a ``.md`` file does,
    so it must not escape the text rules.
    """
    license_file = tmp_path / "LICENSE"
    license_file.write_text(f"Contact: {_CONTACT}\n", encoding="utf-8")
    violations = find_violations(tmp_path, [Path("LICENSE")])
    assert any("personal email" in item for item in violations)


def test_scanned_text_covers_documented_and_extensionless_files() -> None:
    """Read every documented text extension and every extensionless file."""
    for name in ("README.md", "module.py", "pyproject.toml", "notes.txt", "ci.yml", "config.yaml"):
        assert is_scanned_text(Path(name))
    assert is_scanned_text(Path("LICENSE"))
    assert not is_scanned_text(Path("figure.png"))
    assert not is_scanned_text(Path("archive.zip"))


def test_unreadable_tracked_file_is_reported_as_a_violation(tmp_path: Path) -> None:
    """Report a tracked file that cannot be read instead of skipping the scan.

    A tracked file that is missing from the working tree was never checked, so
    claiming that the boundary holds would claim a coverage the scan does not have.
    """
    violations = find_violations(tmp_path, [Path("docs/ABSENT.md")])
    assert any("could not be read" in item for item in violations)


def test_url_exemptions_cover_both_introduction_documents() -> None:
    """Keep the external-URL exemptions limited to the two reference-list documents."""
    assert URL_EXEMPT_PATHS == frozenset(
        {Path("docs/INTRODUCTION.md"), Path("docs/EXTENDED_INTRODUCTION.md")}
    )
