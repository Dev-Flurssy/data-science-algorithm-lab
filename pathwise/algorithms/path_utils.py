

def calculate_path_cost(graph, path):
    total_cost = 0

    for current, next_vertex in zip(path, path[1:]):
        total_cost += graph[current][next_vertex]

    return total_cost



def get_path_details(graph, path):
    details = []

    for current, next_vertex in zip(path, path[1:]):
        weight = graph[current][next_vertex]

        details.append({
            'from': current, 
            'to': next_vertex,
            'weight': weight
        })

    return details