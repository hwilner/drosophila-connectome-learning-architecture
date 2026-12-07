# Results Register

This document is the repository's **qualitative, paper-style results register**. It
collects the completed and planned outcome tables in one place, in captioned
paper style. It is deliberately **qualitative-only**: the release boundary bars
numerical outcomes, source-specific metadata, and derived artifacts from the
tracked tree, so every entry below states direction and status in words rather
than numbers (see [RELEASE_BOUNDARY.md](RELEASE_BOUNDARY.md)).

This register is **not** the root `results.md`. The root file is the automated
software-verification record and is maintained separately; it is not edited by
hand. This register is the scientific record: completed work, safeguards, and
one pre-registered shell table for the gated future analysis.

## Completed tables

| Component | Authorizing issues | Status | Outcome |
|---|---|---|---|
| Directed-graph representation and reference-family setup | #1, #2 | Completed, archived | A fixed labelled directed representation and two constrained reference families were established for the limited structural comparisons. |
| Convergence diagnostic | #3, #7 | Completed, archived | Non-discriminative under both predefined reference families; it does not support enrichment or depletion. |
| Reciprocal-pair diagnostic | #3, #8 | Completed, archived | Its direction changed across the two predefined reference families; it does not support a reference-independent result. |
| Feed-forward-triangle diagnostic | #9 | Defined, synthetic-tested only | The ordered triangle counter is verified on synthetic in-memory graphs; no empirical calculation has been run and none is recorded here. |
| Status-language review | #4, #9, #10 | Completed | Documentation consistently distinguishes completed, non-supportive, and unrun work. |

**Table 1.** Research-component status: completed work, its authorizing issues,
and its qualitative outcome. Supportive, non-supportive, and unrun work are
reported together; the table deliberately contains no numerical outcomes.

| Safeguard | Covering synthetic test | Authorizing issue | Status |
|---|---|---|---|
| `collapse_edges` raises when no eligible non-self edge remains | `tests/test_primary_graph.py::test_collapse_edges_omits_self_edges_and_aggregates_pairs` | #11 | Completed |
| Convergence counting rejects a nonpositive predecessor threshold | `tests/test_motif_counts.py::test_convergent_target_count_rejects_invalid_threshold` | #12 | Completed |
| Degree-preserving rewiring rejects a nonpositive swap multiplier | `tests/test_null_models.py::test_degree_preserving_null_rejects_nonpositive_multiplier` | #14 | Completed |
| Class-constrained rewiring rejects an incomplete class assignment | `tests/test_class_constrained_null_models.py::test_class_constrained_null_rejects_missing_assignment` | #15 | Completed |
| Feed-forward counting returns zero when any ordered group is empty | `tests/test_m3_feed_forward_triangle.py::test_feed_forward_helper_requires_all_directed_edges` | #13 | Completed |
| Reciprocal-pair counting rejects overlapping groups rather than double-counting | `tests/test_motif_counts.py::test_reciprocal_pair_count_rejects_overlapping_groups` | #23 | Completed |
| Scanner covers every tracked text file and scoped exemptions | `tests/test_check_public_release_boundary.py` | #24, #25 | Completed |

**Table 2.** Software-safeguard record: each safeguard, the synthetic test that
pins it, and its authorizing issue. These tests verify implementation behavior
on synthetic in-memory fixtures; they establish nothing about any real graph.

| Date | Scope | Outcome |
|---|---|---|
| 2026-11-02 | Test suite against the then-current `main` | 24 passed, 0 failed |
| 2026-11-28 | Fresh clone, pinned dependencies, all three documented validation commands (two local runs and the first continuous-integration run on Python 3.11, 3.12, 3.13) | 34 passed, 0 failed; boundary check passed; byte-compilation clean, on each run |
| 2026-12-07 | Clean-room reconstruction of `main` @ `20355a7`, pinned dependencies (networkx 3.6.1, pytest 9.1.1), all three documented validation commands, run before and after this documentation change | 34 passed, 0 failed; boundary check passed; byte-compilation clean |

**Table 3.** Validation record. The first two rows summarize the standing
software-verification record in the root `results.md`; the third row records
this run, in which the reconstructed sources and tests were verified
bit-identical to the committed blobs before execution. These rows verify that
the code behaves as specified; they are not empirical results.

## Pre-registered shell table

| Planned comparison | Columns fixed in advance | Gate |
|---|---|---|
| Feed-forward-triangle diagnostic on a maintainer-approved graph, reported against **both** predefined reference families | Diagnostic definition (ordered first-to-middle, middle-to-final, first-to-final edges); reference family (each of the two approved families); qualitative direction; whether the direction is consistent across families; stated representation rules | Issue #18 (scientific-owner gate) and its children #19 (pre-calculation decision checklist), #20 (materials and outputs data-boundary statement), and #21 (owner-gate approval step) |

**Table 4.** Pre-registered captioned shell table for the gated future
analysis. The columns are fixed in advance so that any later calculation is
reported under both approved reference families rather than under a favorable
one. No graph has been supplied and no calculation has been run: the table is
a structural placeholder by design, and filling it requires that issue #18 and
its children complete first. Any such calculation and its materials remain
outside this public tree unless separately approved.

## Figure inventory

- **Figure 1 (committed, planning):** `docs/figures/01-concept-schematic.png` —
  concept schematic of the pipeline from wiring diagram to directed graph,
  motif counting, and the degree-preserving shuffle; editable Mermaid source
  in [docs/concept_figure.md](concept_figure.md). It is an illustration and
  carries no result.
- **Planned result figures:** none in the public tree. Figures and rendered
  assets are dropped from this tree by design (see
  [DEFERRED_AND_DROPPED_DIRECTIONS.md](DEFERRED_AND_DROPPED_DIRECTIONS.md)),
  because visual artifacts can encode results or provenance.

## Provenance and null-result policy

- Every entry in this register is qualitative and carries its authorizing
  issue number, so a reviewer can trace each statement to the public task
  record.
- Supportive, non-supportive, and unrun work are reported together, following
  the standing conclusion: the completed diagnostics are inconclusive for
  enrichment, mechanism, or causal interpretation, and the reciprocal-pair
  statistic is materially sensitive to the chosen reference architecture.
- Null and non-discriminative outcomes are retained in the record on the same
  footing as supportive ones; none of them is treated as a failed run.
- Software-verification outcomes (test counts, scanner passes, byte-compilation)
  belong to the root `results.md`; this register cites them only as validation
  context and does not duplicate the automated log.
