import time


def dfs_traversal(graph, start):
    if not graph:
        raise ValueError('Please insert a Graph')

    if start not in graph:
        raise ValueError('Starting vertex does not exist in Graph')

    stack = []
    visited = set()
    traversal = []

    stack.append(start)
    visited.add(start)

    while stack:
        current = stack.pop()
        traversal.append(current)

        for neighbor in graph[current]:
            if neighbor not in visited:
                stack.append(neighbor)
                visited.add(neighbor)

    return traversal



def benchmark_dfs(graph, start):
    start_time = time.perf_counter()
    
    traversal = dfs_traversal(graph, start)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return traversal, execution_time