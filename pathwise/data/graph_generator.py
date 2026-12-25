import random
import time

def generate_graph(num_vertices, average_degree=3):
    if num_vertices < 1:
        raise ValueError('Vertices must be 1 and above')
    
    if average_degree <= 0:
        raise ValueError('average_degree must be greater than 0')
    
    vertices = []

    for num in range(num_vertices):
        label = 'V' + str(num)
        vertices.append(label)

    graph = {}
    
    for vertice in vertices:
        graph[vertice] = {}

    for index, vertex in enumerate(vertices):
        if index == 0:
            continue
        
        choices = vertices[:index]
        parent = random.choice(choices)

        weight = 250
        graph[vertex][parent] = weight
        graph[parent][vertex] = weight

    if num_vertices > 1:
        target_edges = (num_vertices * average_degree) // 2
        max_edges = (num_vertices * (num_vertices - 1)) // 2
        target_edges = min(target_edges, max_edges)
        
        current_edges = num_vertices - 1
        extra_edges = target_edges - current_edges 
        
        added_edges = 0
        
        while added_edges < extra_edges:
            vertex_a = random.choice(vertices)
            vertex_b = random.choice(vertices)
            
            if vertex_a != vertex_b and vertex_b not in graph[vertex_a]:
                weight = 250
                graph[vertex_a][vertex_b] = weight
                graph[vertex_b][vertex_a] = weight
                
                added_edges += 1
    
    return graph


def generate_graph_weight(num_vertices, average_degree=3):
    if num_vertices < 1:
        raise ValueError('Vertices must be 1 and above')
    
    if average_degree <= 0:
        raise ValueError('average_degree must be greater than 0')
    
    vertices = []

    for num in range(num_vertices):
        label = 'V' + str(num)
        vertices.append(label)

    graph = {}
    
    for vertice in vertices:
        graph[vertice] = {}

    for index, vertex in enumerate(vertices):
        if index == 0:
            continue
        
        choices = vertices[:index]
        parent = random.choice(choices)

        weight = random.randint(1, 1000)
        graph[vertex][parent] = weight
        graph[parent][vertex] = weight

    if num_vertices > 1:
        target_edges = (num_vertices * average_degree) // 2
        max_edges = (num_vertices * (num_vertices - 1)) // 2
        target_edges = min(target_edges, max_edges)
        
        current_edges = num_vertices - 1
        extra_edges = target_edges - current_edges 
        
        added_edges = 0
        
        while added_edges < extra_edges:
            vertex_a = random.choice(vertices)
            vertex_b = random.choice(vertices)
            
            if vertex_a != vertex_b and vertex_b not in graph[vertex_a]:
                weight = random.randint(1, 1000)
                
                graph[vertex_a][vertex_b] = weight
                graph[vertex_b][vertex_a] = weight
                
                added_edges += 1
    
    return graph



def get_graph_statistics(graph):
    if not graph:
        return None

    vertices = len(graph)
    adjacencies = sum(len(neighbors) for neighbors in graph.values())
    unique_edges = adjacencies // 2
    average_degree = adjacencies / vertices

    return vertices, adjacencies, unique_edges, average_degree



def benchmark_dijkstra(graph, start, destination):
    start_time = time.perf_counter()
    path = dijkstra(start, destination)
    end_time = time.perf_counter()
    execution_time = end_time - start_time

    return path, execution_time