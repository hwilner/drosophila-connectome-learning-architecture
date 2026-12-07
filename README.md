# Drosophila Connectome Learning Architecture

This independent research repository records a completed structural assessment of a labelled directed *Drosophila* connectome and provides data-free graph utilities for transparent review and extension.

## Introduction

Do the small directed patterns of a connectome — convergence, reciprocal pairs, feed-forward triangles — differ from what a constrained random wiring would produce? This repository records the completed answer for one fixed labelled directed representation: two predefined structural diagnostics were run against two constrained reference families, and neither supports a robust enrichment or depletion claim. The convergence diagnostic was non-discriminative under both reference families, and the reciprocal-pair diagnostic changed direction when the reference family changed. The ordered feed-forward-triangle diagnostic is defined and synthetic-tested but has never been run empirically.

What the completed work does establish is methodological: the choice of constrained reference architecture materially affects the reciprocal-pair statistic, so the comparison graph is part of the question being asked, not a background technical choice. The full question, scope, and standing conclusion are in [docs/INTRODUCTION.md](docs/INTRODUCTION.md).

## Extended introduction

A from-zero-background walkthrough of the same material — what a wiring diagram is, how it becomes a directed graph, what motifs are, and why a motif count only means something against a reference family — is in [docs/EXTENDED_INTRODUCTION.md](docs/EXTENDED_INTRODUCTION.md), including a hand-counted four-node worked example. The pipeline is summarized in Figure 1.

![Concept schematic of the pipeline from wiring diagram to directed graph, motif counting, and the degree-preserving shuffle](docs/figures/01-concept-schematic.png)

**Figure 1.** Concept schematic of the repository's pipeline. A connectome (wiring diagram) becomes a directed graph; motifs are counted on it; a degree-preserving shuffle generates randomized reference graphs that keep every node's in- and out-degree fixed; and a motif count is judged against that reference family — different reference families can legitimately give different answers. Editable Mermaid source: [docs/concept_figure.md](docs/concept_figure.md); the exemption rationale for the illustration path is in [docs/RELEASE_BOUNDARY.md](docs/RELEASE_BOUNDARY.md).

## Materials and methods

The retained public code is a small set of **data-free** in-memory utilities: every function takes caller-supplied records, and nothing reads files, retrieves material, or writes outputs. `src/primary_graph.py` selects labelled nodes and collapses repeated directed edges while omitting self-loops; `src/null_models.py` rewires a directed graph while preserving its degree signature; `src/class_constrained_null_models.py` additionally preserves edge counts across caller-supplied class blocks; `src/motif_counts.py` counts caller-defined convergence, reciprocal cross-group pairs, and ordered feed-forward triangles through a minimal two-method protocol; `src/m3_feed_forward_triangle.py` is a compatibility wrapper whose historical name loads no data and makes no empirical claim.

Design decisions recorded in [docs/METHODS.md](docs/METHODS.md): data-free by construction so a reviewer can verify the entire computational surface; protocol-based motif counting decoupled from any graph library; invalid input fails loudly rather than silently coercing; rewiring verifies its own invariants (degrees, class blocks, no self-loops) after every run; randomized routines use a local generator with an explicit seed; and weights collapse while topology rewires, keeping the null families binary and simple. Synthetic in-memory tests pin each documented behavior, and the release-boundary scanner `tools/check_public_release_boundary.py` keeps the tracked tree free of data, outputs, and source provenance.

**Research plan.** The task graph lives entirely in the issue tracker (24 atomic issues, no separate task file): 18 closed, 6 open. Open cards and their dependencies:

| Issue | Size | Status | Depends on |
|---|---|---|---|
| #16 Integrate completed motif safeguards into methods language | S | Open | Blocked by #9, #12, #13 — all closed, prerequisites complete; confirm the `blocked` label with a maintainer before editing |
| #17 Integrate completed rewiring guard coverage into engineering guidance | S | Open | Blocked by #11, #14, #15 — all closed, prerequisites complete; confirm the `blocked` label with a maintainer before editing |
| #18 Plan the scientific-owner gate for any triangle extension | M | Open umbrella | No prerequisite; tracks children #19, #20, #21 |
| #19 Draft the pre-calculation decision checklist | S | Open | No prerequisite |
| #20 Draft the materials and outputs data-boundary statement | XS | Open | No prerequisite |
| #21 Draft the owner-gate approval step for the checklist | XS | Open | Blocked by #19 and #20, both open — still blocked |

Closed cards: #1 and #2 (archive of the directed representation and reference-family setup), #3 (archive of the convergence and reciprocal-pair diagnostics), #4 (status-language review), #5 (synthetic edge-case coverage proposal), #6 (gated feed-forward-triangle comparison card), #7 and #8 (archives of the two diagnostic statuses), #9 and #10 (interpretation-limit clarifications), #11 through #15 (synthetic edge-case tests), and #23 through #25 (scanner scope and motif-counter correctness work). The merged pull request that delivered the scanner and null-model corrections occupies number 22 in the shared issue-and-request numbering. Issues #18 through #21 are planning prose behind the Repository Scientific Owner Gate and authorize no calculation, no data access, and no empirical analysis.

## Results

| Completed work | Outcome |
|---|---|
| Directed-graph representation and structural audits | A fixed labelled directed representation and two constrained reference families were established for the limited structural comparisons. |
| Convergence diagnostic | Non-discriminative under both predefined reference families; it does not support enrichment or depletion. |
| Reciprocal-pair diagnostic | Its direction changed across the two predefined reference families; it does not support a reference-independent result. |
| Feed-forward triangle diagnostic | Formally defined and tested on synthetic graphs only; no empirical calculation has been run. |

**Table 1.** Research status carried over verbatim from the standing record: completed work and its qualitative outcome, with supportive, non-supportive, and unrun work reported together.

**Current conclusion:** the completed diagnostics are **inconclusive for enrichment, mechanism, or causal interpretation**. They do demonstrate that the choice of constrained reference architecture materially affects the reciprocal-pair statistic.

The qualitative, paper-style results register is [docs/RESULTS.md](docs/RESULTS.md): completed component-status and safeguard tables, a validation record, and one pre-registered captioned shell table gated on issue #18 and its children. The root `results.md` remains the automated software-verification record and is not the scientific register.

## What is included

| Path | Contents |
|---|---|
| `src/` | In-memory labelled directed-graph, null-model, and motif utilities. |
| `tests/` | Synthetic tests for graph, rewiring, and motif invariants. |
| `tools/check_public_release_boundary.py` | Tracked-text and tracked-path release-boundary scanner. |
| `.github/workflows/ci.yml` | Continuous-integration workflow running the validation commands below. |
| `docs/` | Research status, methods scope, deferred directions, and contribution guidance. |

## Use and validation

The pinned dependencies require Python 3.11 or newer. Install the Python requirements in an isolated environment, then run the three validation commands:

```bash
python -m pytest -q
python tools/check_public_release_boundary.py
python -m compileall -q src tests tools
```

## Keywords

*Drosophila*, connectomics, directed graphs, null models, network science, computational neuroscience, reproducible structural analysis.

## Contributing

Contributions are welcome for data-free graph methods, synthetic tests, documentation, accessibility, and release safeguards. Please read [Contributing](CONTRIBUTING.md) and the [research status](docs/STATUS_AND_PLAN.md) before opening a change.

## Documentation

- [Introduction for new readers](docs/INTRODUCTION.md)
- [Extended introduction from zero background](docs/EXTENDED_INTRODUCTION.md)
- [Methods and contributor decision guide](docs/METHODS.md)
- [Results register (qualitative)](docs/RESULTS.md)
- [Current results and discussion](docs/CURRENT_RESULTS_AND_DISCUSSION.md)
- [Research status and plan](docs/STATUS_AND_PLAN.md)
- [Methods scope](docs/METHODS_SCOPE.md)
- [Release boundary](docs/RELEASE_BOUNDARY.md)
- [Deferred and dropped directions](docs/DEFERRED_AND_DROPPED_DIRECTIONS.md)
