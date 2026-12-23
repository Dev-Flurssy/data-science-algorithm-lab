from algorithms.dfs import dfs_traversal


def test_dfs_isolated_vertex():
    graph = {
        'A': {}
    }
    
    assert dfs_traversal(graph, 'A') == ['A']