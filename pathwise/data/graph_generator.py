import random

def generate_graph(num_vertices):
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

        
    return graph
    