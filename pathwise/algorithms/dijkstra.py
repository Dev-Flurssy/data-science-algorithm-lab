import heapq


def dijkstra(graph, start, destination):
    distances = {vertex: float('inf') for vertex in graph}
    distances[start] = 0
    
    priority_queue = [(0, start)]
    
    previous = {vertex: None for ver vertex in graph}

    if not graph:
        raise ValueError('Please insert a Graph')

    if start not in graph:
        raise ValueError('Starting vertex does not exist in Graph')
        
    if destination not in graph:
        raise ValueError('Destination does not exist in Graph')