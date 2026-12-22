def generate_graph(num_vertices):
    vertices = []

    for num in range(num_vertices):
        label = 'V' + str(num)
        vertices.append(label)

    return vertices

    graph = {}
    
    for vertice in vertices:
        graph[vertice] = {}

    return graph