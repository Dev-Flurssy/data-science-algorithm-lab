from collections import deque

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