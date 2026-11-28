"""Synthetic checks for in-memory directed motif-counting helpers."""

import pytest

from motif_counts import (
    count_convergent_targets,
    count_feed_forward_triangles,
    count_reciprocal_cross_group_pairs,
)


class SimpleDiGraph:
    """Provide the minimal directed-graph protocol needed by these checks."""

    def __init__(self, edges: list[tuple[int, int]]) -> None:
        """Initialize a graph from synthetic directed edge pairs.

        Args:
            edges: Directed pairs included in the in-memory fixture.
        """
        self._edges = set(edges)
        self._predecessors: dict[int, set[int]] = {}
        for source, target in edges:
            self._predecessors.setdefault(target, set()).add(source)

    def predecessors(self, node: int) -> set[int]:
        """Return synthetic predecessors for a node.

        Args:
            node: Node identifier to inspect.

        Returns:
            Set of predecessor node identifiers.
        """
        return self._predecessors.get(node, set())

    def has_edge(self, source: int, target: int) -> bool:
        """Return whether a synthetic directed edge is present.

        Args:
            source: Candidate edge source.
            target: Candidate edge target.

        Returns:
            True when the fixture contains the directed edge.
        """
        return (source, target) in self._edges


def test_convergent_target_count_uses_distinct_predecessors() -> None:
    """Count synthetic targets that meet a distinct-predecessor threshold."""
    graph = SimpleDiGraph([(1, 10), (2, 10), (1, 11), (3, 12), (4, 12), (5, 12)])
    assert count_convergent_targets(graph, {1, 2, 3, 4, 5}, {10, 11, 12}) == 2


def test_convergent_target_count_rejects_invalid_threshold() -> None:
    """Reject thresholds that cannot define a positive predecessor requirement.

    Covers both the zero threshold and a negative threshold; each must raise
    ``ValueError`` whose message keeps communicating the positive minimum.
    """
    # An empty in-memory fixture suffices: the guard fires before any lookup.
    for invalid_threshold in (0, -1):
        try:
            count_convergent_targets(SimpleDiGraph([]), set(), set(), minimum_sources=invalid_threshold)
        except ValueError as error:
            assert "at least one" in str(error)
        else:
            raise AssertionError("Expected ValueError for a nonpositive threshold")


def test_reciprocal_pair_count_requires_both_directions() -> None:
    """Count each synthetic cross-group reciprocal pair exactly once."""
    graph = SimpleDiGraph([(1, 10), (10, 1), (2, 10), (11, 2), (1, 2), (10, 11)])
    assert count_reciprocal_cross_group_pairs(graph, {1, 2}, {10, 11}) == 1


def test_feed_forward_triangle_count_requires_all_edges() -> None:
    """Count only complete synthetic ordered feed-forward triples."""
    graph = SimpleDiGraph([(1, 10), (10, 100), (1, 100), (10, 1), (100, 10)])
    assert count_feed_forward_triangles(graph, {1}, {10}, {100}) == 1


class ParallelEdgeDiGraph:
    """Provide a directed-graph double whose predecessors repeat per parallel edge.

    A graph that keeps parallel edges reports a predecessor once for every edge
    that carries it, which is the behaviour this fixture reproduces.
    """

    def __init__(self, edges: list[tuple[int, int]]) -> None:
        """Initialize a graph from synthetic directed edge pairs.

        Args:
            edges: Directed pairs included in the in-memory fixture.
        """
        self._edges = list(edges)
        self._predecessors: dict[int, list[int]] = {}
        for source, target in edges:
            self._predecessors.setdefault(target, []).append(source)

    def predecessors(self, node: int) -> list[int]:
        """Return predecessors, repeating a node once per parallel edge.

        Args:
            node: Node identifier to inspect.

        Returns:
            List of predecessor node identifiers, one entry per incident edge.
        """
        return list(self._predecessors.get(node, []))

    def has_edge(self, source: int, target: int) -> bool:
        """Return whether a synthetic directed edge is present.

        Args:
            source: Candidate edge source.
            target: Candidate edge target.

        Returns:
            True when the fixture contains the directed edge.
        """
        return (source, target) in self._edges


def test_convergent_target_count_ignores_parallel_edge_multiplicity() -> None:
    """Count distinct predecessors, not parallel edges, toward the threshold.

    The documented contract counts *distinct* eligible predecessors. The fixture
    carries three parallel edges from a single source plus one edge from a second
    source, so the target has two distinct predecessors but four incident edges.
    A three-source threshold must not be met by edge multiplicity alone.
    """
    graph = ParallelEdgeDiGraph([(1, 10), (1, 10), (1, 10), (2, 10)])
    assert count_convergent_targets(graph, {1, 2}, {10}, minimum_sources=3) == 0
    # The same fixture does meet a two-source threshold, which pins the rejection
    # above to the multiplicity handling rather than to a graph that never matches.
    assert count_convergent_targets(graph, {1, 2}, {10}, minimum_sources=2) == 1


def test_reciprocal_pair_count_rejects_overlapping_groups() -> None:
    """Refuse groups that share a node instead of counting one reciprocal pair twice.

    With one node in both groups the same pair is reachable as ``(first, second)``
    and as ``(second, first)``, so the pair count would double without an error.
    The helper therefore rejects the overlap instead of returning a number that
    looks like a pair count but is not one.
    """
    graph = SimpleDiGraph([(1, 2), (2, 1)])
    with pytest.raises(ValueError, match="must not share a node"):
        count_reciprocal_cross_group_pairs(graph, {1, 2}, {1, 2})
