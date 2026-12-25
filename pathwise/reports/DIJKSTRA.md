# Dijkstra's Algorithm – PathWise

## 1. Overview

Dijkstra's algorithm is a graph traversal and shortest-path algorithm used to find the minimum-cost path between a starting vertex and a destination in a weighted graph.

In PathWise, Dijkstra is implemented using a weighted, undirected graph represented by an adjacency list.

The algorithm considers the accumulated weight of each possible route and prioritises the vertex with the smallest known distance.

### Objectives

- Find the minimum-cost path between two locations.
- Support weighted graph networks.
- Handle disconnected graphs.
- Reject negative edge weights.
- Evaluate performance across different graph sizes and densities.

## 2. Implementation

### Data structures

The implementation uses:

- **Dictionary:** Stores the shortest known distance to each vertex.
- **Priority queue:** Determines which vertex should be processed next.
- **Predecessor dictionary:** Tracks the previous vertex in the shortest path.
- **Heapq:** Python's built-in min-heap implementation.

### Algorithm implementation

The implementation is located in `algorithms/dijkstra.py`.

```python
import heapq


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

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    if distances[destination] == float('inf'):
        return None

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    return path
```

## 3. How the algorithm works

### Step 1: Initialisation

Every vertex receives an initial distance of infinity, except the starting vertex, which receives zero.

```python
distances = {vertex: float('inf') for vertex in graph}
distances[start] = 0
```

This represents the fact that the starting location has zero distance from itself.

### Step 2: Priority queue

The starting vertex is inserted into the min-heap.

```python
priority_queue = [(0, start)]
```

The priority queue ensures that the vertex with the smallest accumulated distance is processed first.

### Step 3: Relaxation

For every neighbouring vertex, the algorithm calculates a possible new distance.

```python
new_distance = current_distance + weight
```

If the new distance is smaller than the previously recorded distance, the algorithm updates the distance and predecessor.

```python
if new_distance < distances[neighbor]:
    distances[neighbor] = new_distance
    previous[neighbor] = current_vertex
```

The updated entry is then inserted into the priority queue.

### Step 4: Handling outdated entries

Because the implementation uses lazy heap updates, a vertex may have multiple entries in the priority queue.

```python
if current_distance > distances[current_vertex]:
    continue
```

This skips outdated entries whose distances have already been improved.

### Step 5: Early termination

```python
if current_vertex == destination:
    break
```

The algorithm stops when the destination is removed from the priority queue with its current best-known distance.

This is safe because all edge weights are nonnegative.

### Step 6: Path reconstruction

The predecessor dictionary is used to reconstruct the shortest path, starting from the destination and working backwards.

```python
path = []
current = destination

while current is not None:
    path.append(current)
    current = previous[current]

path.reverse()
```

## 4. Important design decisions

| Decision | Reason |
|---|---|
| Adjacency list | Efficient representation of sparse graphs |
| Min-heap | Efficiently retrieves the smallest known distance |
| Nonnegative weights | Required for Dijkstra's correctness |
| Predecessor dictionary | Allows reconstruction of the route |
| Early termination | Avoids unnecessary processing after reaching the destination |
| Lazy heap updates | Avoids needing a decrease-key operation |

## 5. Complexity analysis

Using an adjacency list and binary min-heap:

**Time complexity**

O((V + E) log V)

Where:

- V represents the number of vertices.
- E represents the number of edges.
- log V represents the cost associated with heap operations.

Python's lazy-duplicate heap can contain up to O(E) entries. For a simple connected graph, the commonly stated bound above applies.

**Auxiliary space complexity**

O(V + E)

The distance and predecessor dictionaries require O(V) space, while the priority queue can require O(E) space in the worst case.

The input graph itself requires O(V + E) storage and is not included in auxiliary space.

## 6. Testing

The implementation was tested using pytest.

**Test coverage included:**

1. Shortest path between two vertices.
2. Cheapest path selection.
3. Same starting vertex and destination.
4. Invalid destination.
5. Multiple possible routes.
6. Equal total-weight routes.
7. Empty graph.
8. Invalid starting vertex.
9. Negative edge weights.
10. Zero edge weights.
11. Positive edge weights.
12. More expensive route versus cheaper route.
13. Outdated priority-queue entries.
14. Isolated vertices.
15. Decimal edge weights.

**Test result: 15 tests passed.**

## 7. Benchmarking experiments

### Experiment 1: Graph size

**Objective:** Investigate how Dijkstra's execution time changes as the number of vertices and edges increases.

Methodology:

- Generated weighted random graphs.
- Used average degree approximately 3.
- Tested graph sizes from 1 to 50,000 vertices.
- Used the same start and destination for repeated runs.
- Performed one warm-up run.
- Conducted 20 timed repetitions.
- Used median execution time.

Selected results:

| Vertices | Edges | Median time (seconds) |
|---:|---:|---:|
| 100 | 150 | 0.000222 |
| 1,000 | 1,500 | 0.002105 |
| 10,000 | 15,000 | 0.022736 |
| 25,000 | 37,500 | 0.099946 |
| 50,000 | 75,000 | 0.348715 |

**Finding:**

Execution time generally increased as graph size increased. This is consistent with the expected computational work of Dijkstra's algorithm.

### Experiment 2: Graph density

**Objective:** Investigate how increasing the number of connections affects Dijkstra's performance while keeping the number of vertices constant.

Configuration:

- Vertices: 1,000.
- Sparse average degree: 3.
- Medium average degree: 10.
- Dense average degree: 50.

Initial experiment:

| Graph | Edges | Median time |
|---|---:|---:|
| Sparse | 1,500 | 0.001286 s |
| Medium | 5,000 | 0.001994 s |
| Dense | 25,000 | 0.012822 s |

### Multiple random graph experiment

To improve the reliability of the density experiment, multiple independently generated graphs were tested.

Methodology:

- 10 independently generated graphs per density.
- 20 timed repetitions per graph.
- Median execution time calculated for each graph.
- Overall median calculated from the 10 graph-level medians.

Results:

| Graph | Edges | Overall median |
|---|---:|---:|
| Sparse | 1,500 | 0.002183 s |
| Medium | 5,000 | 0.004321 s |
| Dense | 25,000 | 0.013814 s |

**Finding:**

Execution time increased as graph density increased.

The dense graph took approximately 6.33 times longer than the sparse graph in this experiment.

This is consistent with the expectation that more edges can result in additional neighbour examinations and priority-queue operations.

## 8. Limitations and considerations

- Dijkstra does not support negative edge weights.
- Randomly generated graphs may produce different shortest-path workloads.
- Execution times can vary due to CPU scheduling, memory allocation and other runtime conditions.
- The experiments use randomly generated networks rather than actual road-network datasets.
- The current implementation returns one shortest path when multiple routes have equal total weight.

## 9. Conclusion

Dijkstra's algorithm was successfully implemented and tested as a weighted shortest-path algorithm within PathWise.

The implementation uses an adjacency list, a binary min-heap and predecessor tracking to identify minimum-cost routes.

Testing confirmed its behaviour across different graph configurations, including disconnected graphs, isolated vertices, zero-weight edges, decimal weights and outdated priority-queue entries.

The benchmarking experiments demonstrated that execution time generally increases with graph size and density.

These findings provide a foundation for extending PathWise with additional shortest-path algorithms and more advanced route-planning capabilities.