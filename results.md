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

The 2026-11-02 row is kept as history. Its count of 24 reflects the suite as it stood
before the 2026-11-28 fixes; the suite now holds 34 tests.

### The 2026-11-28 run in detail

Executed in a **fresh clone** of this repository at commit `3e04079`, in a new
virtual environment holding only the pinned `requirements.txt` dependencies:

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

## What this establishes

- The code imports cleanly and **34 tests pass with 0 failures** in a fresh clone
  with only the pinned dependencies installed.
- The release-boundary scanner reports a clean tree, and the sources byte-compile.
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
- **Only the Python 3.11 interpreter was exercised locally.** The workflow in
  `.github/workflows/ci.yml` runs the same three commands on Python 3.11, 3.12,
  and 3.13; a green run there is the record for the other two interpreters.

## Negative and unverified results

Recorded explicitly, so they are not mistaken for successes:

- **No empirical result was reproduced for this repository.** Any finding
  described in the README or `docs/` was not re-derived here.
- **The test suite passing is not evidence the research is correct.** It is
  evidence the code is internally consistent.
- **The continuous-integration workflow was added by the 2026-11-28 work and was
  not exercised by the run recorded above**, which was executed locally. Its
  outcome on the merged commit is a separate record.

## Reproducing

```bash
python -m pytest -q
python tools/check_public_release_boundary.py
python -m compileall -q src tests tools
```
