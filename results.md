# Results

This document is a **software-verification record**. It reports what was executed in
this repository, when, and what those executions do and do not establish. It is not
a scientific result document: it contains no empirical finding, no statistical
estimate, and no outcome claim about any graph.

## Verification runs

| Date | Commit | Scope | Outcome | Environment |
|---|---|---|---|---|
| 2026-11-02 | `f6407e5` | Test suite only, against the then-current `main` | 24 passed, 0 failed, 0 errors, 0 skipped | Python 3.11, CPU-only, no GPU |
| 2026-11-28 | `3e04079` | Fresh clone, pinned dependencies only, all three documented validation commands | 34 passed, 0 failed, 0 errors, 0 skipped; boundary check passed for 30 tracked paths (3 under a documented exemption); byte-compilation clean | Python 3.11, CPU-only, no GPU, fresh virtual environment |
| 2026-11-28 | `8975b31` | Fresh clone of `origin` at the merged commit, pinned dependencies only, all three documented validation commands | 34 passed, 0 failed, 0 errors, 0 skipped; boundary check passed for 30 tracked paths (3 under a documented exemption); byte-compilation clean | Python 3.11, CPU-only, no GPU, fresh virtual environment |
| 2026-11-28 | `8975b31` | Continuous-integration workflow on the merged commit, one job per interpreter | 34 passed on each of Python 3.11, 3.12, and 3.13; boundary check passed for 30 tracked paths on each; byte-compilation clean on each | GitHub Actions run 46118536114 on `ubuntu-latest` |

The 2026-11-02 row is kept as history. Its count of 24 reflects the suite as it stood
before the 2026-11-28 fixes; the suite now holds 34 tests.

### The 2026-11-28 local runs in detail

Executed in a **fresh clone** of the repository, in a new virtual environment holding
only the pinned `requirements.txt` dependencies. The third row above repeats the
second against a clone of `origin` at the merged commit.

```bash
python -m pytest -q
python tools/check_public_release_boundary.py
python -m compileall -q src tests tools
```

| Metric | Value |
|---|---|
| Tests passed | **34** |
| Tests failed | 0 |
| Errors | 0 |
| Skipped | 0 |
| Wall clock | 2.12 s |
| Environment | Python 3.11, CPU-only, no GPU, fresh virtual environment |

The shorter form recorded on 2026-11-02 still works as well:

```bash
PYTHONPATH=$PWD:$PWD/src pytest -q
```

### The 2026-11-28 continuous-integration run in detail

The workflow in `.github/workflows/ci.yml` was added by the 2026-11-28 work, so this
is its first run. It was executed on the merged commit `8975b31` as run 46118536114,
with one job per interpreter. Each of the three jobs ran all three documented
validation commands, and each reported the same outcome as the local run above.

## What this establishes

- The code imports cleanly and **34 tests pass with 0 failures** in a fresh clone
  with only the pinned dependencies installed, and on every interpreter the workflow
  covers.
- The release-boundary scanner reports a clean tree, and the sources byte-compile.
- The continuous-integration workflow runs the documented commands and reaches a
  success conclusion on the merged commit.
- That is real evidence, and it is the kind of evidence this project previously
  lacked.

## What this does NOT establish

- **No scientific claim is verified by a passing unit test.** These tests check
  that functions behave as specified -- not that a biological or computational
  hypothesis holds.
- **No benchmark, metric, or comparative result was reproduced.** The unit tests
  are not experiments.
- **Coverage was not measured.** A passing suite can still leave large areas
  untested.
- **Statistical significance was not assessed.** No experiment was run, so there
  is nothing to test.
- **No interpreter outside 3.11, 3.12, and 3.13 was exercised**, and no
  platform other than `ubuntu-latest` was.

## Negative and unverified results

Recorded explicitly, so they are not mistaken for successes:

- **No empirical result was reproduced for this repository.** Any finding
  described in the README or `docs/` was not re-derived here.
- **The test suite passing is not evidence the research is correct.** It is
  evidence the code is internally consistent.
- **The continuous-integration workflow was added by the 2026-11-28 work.** The
  local run recorded above was executed before the workflow existed, so the
  workflow's own outcome is the separate continuous-integration row.

## Reproducing

```bash
python -m pytest -q
python tools/check_public_release_boundary.py
python -m compileall -q src tests tools
```
