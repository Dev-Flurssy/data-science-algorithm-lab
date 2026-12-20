from collections import deque

def bfs(graph, start):
    if not graph or not start:
        return None
    
    queue = deque()
    visited = set()

    queue.append(start)
    visited.add(start)

    while queue:
        current = queue.popleft()

        for neighbor in current:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)

        return

    
    pass