from algorithms.dijkstra import dijkstra
import pytest

# python -m pytest tests/test_dijkstra.py -v

def test_shortest_path_between_two_verices():
    graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2, 'F': 6},
    'E': {'C': 10, 'D': 2, 'F': 3},
    'F': {'D': 6, 'E': 3},
    'G': {}
    }
    
    assert dijkstra(graph, 'A', 'C') == ['A', 'C']



def test_cheapest_path():
    graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2, 'F': 6},
    'E': {'C': 10, 'D': 2, 'F': 3},
    'F': {'D': 6, 'E': 3},
    'G': {}
    }
    
    assert dijkstra(graph, 'A', 'D') == ['A', 'C', 'B', 'D']



def test_same_start_to_destination():
    graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2, 'F': 6},
    'E': {'C': 10, 'D': 2, 'F': 3},
    'F': {'D': 6, 'E': 3},
    'G': {}
    }
    
    assert dijkstra(graph, 'A', 'A') == ['A']



def test_invalid_destination():
    graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2, 'F': 6},
    'E': {'C': 10, 'D': 2, 'F': 3},
    'F': {'D': 6, 'E': 3},
    'G': {}
    }
    with pytest.raises(ValueError):
        dijkstra(graph, 'A', 'I')


def test_multiple_possible_route():
    graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2, 'F': 6},
    'E': {'C': 10, 'D': 2, 'F': 3},
    'F': {'D': 6, 'E': 3},
    'G': {}
    }
    
    assert dijkstra(graph, 'A', 'B') ==  ['A', 'C', 'B']



def test_equal_total_weight():
    graph = {
        'A': {'B': 4, 'C': 3},
        'B': {'A': 4, 'D': 6},
        'C': {'A': 3, 'D': 7},
        'D': {'B': 6, 'C': 7}
    }
    
    assert dijkstra(graph, 'A', 'D') ==  ['A', 'C',  'D']



def test_empty_graph():
    graph = {}
    
    with pytest.raises(ValueError):
        dijkstra(graph, 'A', 'D') 



def test_invalid_start_vertex():
    graph = {
        'A': {'B': 4, 'C': 3},
        'B': {'A': 4, 'D': 6},
        'C': {'A': 3, 'D': 7},
        'D': {'B': 6, 'C': 7}
    }
    
    with pytest.raises(ValueError):
        dijkstra(graph, 'Z', 'D') 



def test_invalid_destination():
    graph = {
        'A': {'B': 4, 'C': 3},
        'B': {'A': 4, 'D': 6},
        'C': {'A': 3, 'D': 7},
        'D': {'B': 6, 'C': 7}
    }
    
    with pytest.raises(ValueError):
        dijkstra(graph, 'A', 'Y') 



def test_negative_edge_weight():
   graph = {
        'A': {'B': 4, 'C': -3},
        'B': {'A': 4, 'D': -6},
        'C': {'A': -3, 'D': 7},
        'D': {'B': -6, 'C': 7}
    }
    
    with pytest.raises(ValueError):
        dijkstra(graph, 'A', 'D') 



def test_zero_edge_weight():
    graph = {
        'A': {'B': 0, 'C': 3},
        'B': {'A': 0, 'D': 6},
        'C': {'A': 3, 'D': 0},
        'D': {'B': 6, 'C': 0}
    }
    
    assert dijkstra(graph, 'A', 'D')  == ['A', 'C', 'D']



def test_positive_edge_weight():
    graph = {
        'A': {'B': 4, 'C': 2},
        'B': {'A': 4, 'C': 1, 'D': 5},
        'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
        'D': {'B': 5, 'C': 8, 'E': 2, 'F': 6},
        'E': {'C': 10, 'D': 2, 'F': 3},
        'F': {'D': 6, 'E': 3},
        'G': {}
    }
    
    assert dijkstra(graph, 'A', 'F') ==  ['A', 'C', 'B', 'D', 'E', 'F']



def test_expensive_to_cheaper_route():
    graph = {
        'A': {'B': 0, 'C': 3},
        'B': {'A': 0, 'D': 6},
        'C': {'A': 3, 'D': 0},
        'D': {'B': 6, 'C': 0}
    }
    
    assert dijkstra(graph, 'A', 'D') ==  ['A', 'C', 'D']



def test_outdated_distance_entry():
    graph = {
        'A': {'B': 1.0, 'C': 3.5, 'D': 4.0},
        'B': {'A': 1.0, 'D': 1.0},
        'C': {'A': 3.5, 'B': 1.0, 'D': 0.5},
        'D': {'A': 4.0, 'B': 1.0, 'C': 0.5, 'E': 3.0}
        'E': {'D': 3.0}
    }
    
    assert dijkstra(graph, 'A', '') ==  ['A', 'B', 'D', 'E']
    



def test_isolated_vertex():
    graph = {
        'A': {'B': 4, 'C': 2},
        'B': {'A': 4, 'C': 1, 'D': 5},
        'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
        'D': {'B': 5, 'C': 8, 'E': 2, 'F': 6},
        'E': {'C': 10, 'D': 2, 'F': 3},
        'F': {'D': 6, 'E': 3},
        'G': {}
    }
    
    assert dijkstra(graph, 'A', 'G') is None


def test_decimal_weight():
    graph = {
        'A': {'B': 1.5, 'C': 2.0},
        'B': {'A': 1.5, 'D': 2.5},
        'C': {'A': 2.0, 'D': 1.0},
        'D': { 'B': 2.5, 'C': 1.0}
    }
    
    assert dijkstra(graph, 'A', 'D')  == ['A', 'C', 'D']
