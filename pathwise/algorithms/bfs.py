from collections import deque
import time
from statistics import median
from data.graph_generator import get_graph_statistics


def bfs_traversal(graph, start):
    if not graph:
        raise ValueError('Please insert a Graph')

    if start not in graph:
        raise ValueError('Starting vertex does not exist in Graph')

    traversal = []

    queue = deque()
    visited = set()

    queue.append(start)
    visited.add(start)

    while queue:
        current = queue.popleft()
        traversal.append( current)
        
        for neighbor in graph[current]:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)
                
    return traversal


    

def bfs(graph, start, destination):
    if not graph:
        raise ValueError('Please insert a Graph')

    if start not in graph:
        raise ValueError('Starting vertex does not exist in Graph')

    if destination not in graph:
        raise ValueError('destination not in Graph')

    if start == destination:
        return [start]

    parent = {start: None}

    queue = deque()
    visited = set()

    queue.append(start)
    visited.add(start)

    found = False

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)
                parent[neighbor] = current

                if neighbor == destination:
                    found = True
                    break

        if found:
            break

    if not found:
        return None

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()
    return path



def benchmark_bfs(graph, start):
    start_time = time.perf_counter()

    traversal = bfs_traversal(graph, start)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return traversal, execution_time



def benchmark_bfs_path(graph, start, destination):
    start_time = time.perf_counter()

    path = bfs(graph, start, destination)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return path, execution_time
    
    



   


 