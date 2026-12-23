from algorithms.dfs import dfs_traversal
import pytest

# python -m pytest tests/test_bfs.py -v


def test_dfs_isolated_vertex():
    graph = {
        'A': {}
    }
    
    assert dfs_traversal(graph, 'A') == ['A']


def test_dfs_disconnected_graph():
    disconnected_graph = {
    'A': {'B': 10},
    'B': {'A': 10},
    'C': {'D': 20},
    'D': {'C': 20}
    }

    assert dfs_traversal(graph, 'A') == ['A']