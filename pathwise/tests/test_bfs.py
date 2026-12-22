from algorithms.bfs import bfs
from data.campus_graph import graph
import pytest

# python -m pytest tests/test_bfs.py -v


def test_bfs():
    result = bfs(graph, 'University Main Gate', 'Administration Building')
    assert result == ['University Main Gate', 'Law Faculty', 'Administration Building']


def test_bfs_longer_route():
    result = bfs(graph, 'University Main Gate', 'Accommodation Area')
    assert result == ['University Main Gate', 'University Library', 'Engineering Building', 'Accommodation Area']


def test_bfs_unreachable_destination():
    disconnected_graph = {
    'A': {'B': 10},
    'B': {'A': 10},
    'C': {'D': 20},
    'D': {'C': 20}
    }

    result = bfs(disconnected_graph, 'A', 'D')
    assert result is None


def test_bfs_same_start_and_destination():
    result = bfs(graph, 'University Main Gate', 'University Main Gate')
    assert result == ['University Main Gate']


def test_bfs_invalid_start():
    with pytest.raises(ValueError):
        bfs(graph, 'unknown', 'Administration Building')


def test_bfs_invalid_destination():
    with pytest.raises(ValueError):
        bfs(graph, 'Administration Building', 'unknown')


def test_bfs_empty_graph():
    empty_graph = {}
    with pytest.raises(ValueError):
        bfs(empty_graph, 'Administration Building', 'University Main Gate')