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