# Release Boundary

## Purpose

This public repository contains data-free graph software, synthetic tests, and a concise qualitative account of completed structural diagnostics. The status record reports what the diagnostics did and did not support without including numerical outputs, source material, or operational records.

## Allowed material

Permitted material includes source code that operates on caller-supplied in-memory records, synthetic tests, standard project configuration, explanatory documentation, and qualitative research-status statements. Any outcome statement must avoid numerical values, source-specific metadata, and causal or mechanistic interpretation; it must state the relevant reference-family limitation.

## Excluded material

Do not track raw or derived data; result tables; figures or figure specifications; downloads; archives; external source material or metadata; access logs; notebooks; caches; generated outputs; or tests that read from or write to repository data or output locations. Do not retain numerical outcomes, source-specific operational descriptions, personal contact information, or external links that function as source provenance.

The `.gitignore` file provides a broad first layer of protection. It does not make an already tracked file safe; tracked content must be reviewed and removed when it violates this boundary.

## Scanner

`tools/check_public_release_boundary.py` deliberately inspects **only paths returned by `git ls-files` and the text of those tracked text files**. It does not enumerate untracked files, read local data directories, download material, or write output. It flags prohibited tracked path categories, common binary/output suffixes, external URLs, personal-email patterns, result-field markers, and tests that reference protected repository locations.

Run it from a Git working tree:

```bash
python tools/check_public_release_boundary.py
```

### What is scanned

Every tracked file whose extension marks it as text is read: `.cfg`, `.ini`, `.md`, `.py`, `.rst`, `.sh`, `.toml`, `.txt`, `.yaml`, and `.yml`. A tracked file with **no** extension, such as `LICENSE` or `Makefile`, is read as text as well, because such a file carries text just as much as a `.md` file does. A tracked file that cannot be read is reported as a violation rather than skipped, so the scanner never reports success for a scan that could not look at the tree.

### Exemptions

Four exemptions are in force. Each is narrower than the rule it exempts, and each is listed here so that a reviewer can tell which files the guard deliberately does not check.

| Exempted path | Rule it is exempt from | Why |
|---|---|---|
| `docs/figures/` | The whole check | It holds the generated illustrations the public documentation links. Only image files belong there. |
| `docs/INTRODUCTION.md` | The external-URL rule only | It carries the verified reference list. Every other rule, including the personal-email and result-field rules, still applies. |
| `docs/EXTENDED_INTRODUCTION.md` | The external-URL rule only | It carries the same verified reference list. Every other rule still applies. |
| `tests/test_check_public_release_boundary.py` | The protected-location rule only | A test for that rule has to spell out the protected directory names to prove they are detected. Every other rule, and the whole of every other tracked file, is still enforced. |

The scanner reports how many tracked paths fall under an exemption, so the size of its deliberate blind spot is visible in its output. Widening an exemption is an owner decision.

The scanner is a conservative guardrail, not a substitute for review. Reviewers should confirm that a change remains data-free and that qualitative status language accurately states both findings and limitations.

## Routine validation

```bash
python -m pytest
python tools/check_public_release_boundary.py
python -m compileall -q src tests tools
```
