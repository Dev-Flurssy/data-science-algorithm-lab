from algorithms.dfs import dfs_traversal
from data.campus_graph import graph
import pytest

# python -m pytest tests/test_dfs.py -v


def test_dfs_isolated_vertex():
    one_graph = {
        'A': {}
    }
    
    assert dfs_traversal(one_graph, 'A') == ['A']



def test_dfs_disconnected_graph():
    disconnected_graph = {
    'A': {'B': 10},
    'B': {'A': 10},
    'C': {'D': 20},
    'D': {'C': 20}
    }

    assert dfs_traversal(disconnected_graph, 'A') == ['A', 'B']



def test_dfs_invalid_start():
    with pytest.raises(ValueError):
        dfs_traversal(graph, 'E')



def test_dfs_empty_graph():
    empty_graph = {}
    with pytest.raises(ValueError):
        dfs_traversal(empty_graph, 'E')


def test_dfs_cycle():
    cyclic_graph = {
        'A': {'B': 10, 'C': 20},
        'B': {'A': 10, 'C': 30},
        'C': {'A': 20, 'B': 30}
    }

    result = dfs_traversal(cyclic_graph, 'A')

    assert len(result) == 3
    assert set(result) == {'A', 'B', 'C'}

