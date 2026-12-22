from collections import deque

def bfs(graph, start):
    if not graph:
        raise ValueError('Please insert a Graph')

    if start not in graph:
        raise ValueError('Starting vertex does not exist in graph')

    queue = deque()
    visited = set()

    queue.append(start)
    visited.add(start)

    traversal_order = []

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        for neighbor in graph[current]:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)

    return traversal_order