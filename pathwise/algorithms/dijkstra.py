import heapq
import time

def dijkstra(graph, start, destination):

    if not graph:
        raise ValueError('Please insert a Graph')

    if start not in graph:
        raise ValueError('Starting vertex does not exist in Graph')

    if destination not in graph:
        raise ValueError('Destination does not exist in Graph')

    distances = {vertex: float('inf') for vertex in graph}
    distances[start] = 0

    priority_queue = [(0, start)]

    previous = {vertex: None for vertex in graph}

    for vertex in graph:
        for neighbor, weight in graph[vertex].items():
            
            if weight < 0:
                raise ValueError('Edge weights must be nonnegative')


    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > distances[current_vertex]:
            continue

        if current_vertex == destination:
            break

        for neighbor, weight in graph[current_vertex].items():
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_vertex

                heapq.heappush(priority_queue, (new_distance, neighbor))

    
    if distances[destination]  == float('inf'):
        return None

    path = []
    current = destination
    
    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()
    return path




def benchmark_dijkstra(graph, start, destination):
    start_time = time.perf_counter()
    
    path = dijkstra(graph, start, destination)
    
    end_time = time.perf_counter()
    
    execution_time = end_time - start_time

    return path, execution_time