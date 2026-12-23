# PathWise – Breadth-First Search (BFS)

## 1. Overview

PathWise is an intelligent route-planning and algorithm-analysis system designed to explore graph traversal and shortest-path algorithms using a real-world-inspired campus network.

This document covers the implementation, testing, and performance analysis of the Breadth-First Search (BFS) algorithm.

BFS is the first search algorithm implemented in PathWise. It provides a foundation for understanding graph traversal and comparing the performance of different algorithms.

## 2. What is Breadth-First Search?

Breadth-First Search (BFS) is a graph traversal algorithm that explores vertices level by level.

Starting from a given vertex, BFS visits its immediate neighbours before exploring vertices at the next level.

BFS uses a **queue (FIFO – First In, First Out)** to determine the order in which vertices are explored.

### Key characteristics

- Explores a graph level by level.
- Uses a queue to manage exploration.
- Uses a visited set to prevent revisiting vertices.
- Can traverse connected components of a graph.
- Finds the path with the fewest edges in an unweighted graph.
- Does not guarantee the minimum total weight in a weighted graph.

## 3. BFS Implementations in PathWise

Two BFS operations were implemented.

### 3.1 BFS Traversal

`bfs_traversal(graph, start)`

This function explores all vertices reachable from a given starting vertex and returns their traversal order.

**How it works:**

1. Validates the graph and starting vertex.
2. Initializes a queue and visited set.
3. Adds the starting vertex to both structures.
4. Removes the next vertex from the queue.
5. Examines its neighbours.
6. Adds unvisited neighbours to the queue and marks them as visited.
7. Continues until the queue is empty.
8. Returns the traversal order.

### 3.2 BFS Shortest-Path Search

`bfs(graph, start, destination)`

This function finds a path from a starting vertex to a destination using the fewest number of edges.

It uses a `parent` dictionary to record how each vertex was discovered.

Once the destination is found, the algorithm reconstructs the path by following the parent relationships backwards and reversing the resulting path.

**Important:** Since the campus graph is weighted, BFS does not necessarily find the route with the lowest total distance. It minimizes the number of edges, not their combined weights. Dijkstra's algorithm will be used later for weighted shortest-path optimization.

## 4. Data Structures Used

| Data structure | Purpose |
|---|---|
| `deque` | Implements the FIFO queue efficiently. |
| `set` | Tracks visited vertices and prevents repeated exploration. |
| `list` | Stores the traversal order and reconstructed path. |
| `dictionary` | Stores parent relationships for path reconstruction. |

## 5. Complexity Analysis

For an adjacency-list graph:

**Time complexity:**

\[
O(V+E)
\]

Where:
- \(V\) represents the number of vertices.
- \(E\) represents the number of edges.

BFS visits each reachable vertex and examines its adjacency relationships.

**Space complexity:**

\[
O(V)
\]

The queue, visited set, parent dictionary, and traversal/path structures require space proportional to the number of vertices.

The graph's own storage is separate and requires \(O(V+E)\) space.

## 6. Testing and Validation

BFS was tested using pytest.

The test suite covered seven scenarios:

| Test | Expected behaviour |
|---|---|
| Basic BFS path | Returns the expected path. |
| Longer route | Finds a path with the fewest edges. |
| Unreachable destination | Returns `None`. |
| Same start and destination | Returns a list containing the starting vertex. |
| Invalid starting vertex | Raises `ValueError`. |
| Invalid destination | Raises `ValueError`. |
| Empty graph | Raises `ValueError`. |

**Test result: 7 passed.**

This confirms that the implemented BFS functions handled the tested scenarios successfully.

## 7. Performance Benchmarking

### 7.1 Benchmark objective

The purpose of benchmarking was to examine how BFS performance changes as graph size and graph density increase.

Two experiments were conducted:

- Varying the number of vertices.
- Keeping the number of vertices constant while varying average degree.

The benchmark used Python's `time.perf_counter()` to measure execution time.

Multiple executions were performed, and the median was used to reduce the influence of unusually high or low measurements.

Graph generation was performed outside the timed section so that the measurements focused on BFS traversal.

### 7.2 Experiment 1: Different graph sizes

The number of vertices was increased while maintaining an approximately constant average degree of 3.

Graph sizes tested:

`1, 5, 10, 50, 100, 500, 1,000, 5,000, 10,000, 50,000, 100,000`

The experiment was designed to investigate how traversal time changes as the graph grows.

The observed trend was increasing execution time as the number of vertices and edges increased, consistent with the expected \(O(V+E)\) complexity.

### 7.3 Experiment 2: Different graph densities

For this experiment, the number of vertices was kept constant at 1,000 while average degree was varied.

| Graph configuration | Vertices | Average degree | Unique edges |
|---|---:|---:|---:|
| Sparse | 1,000 | 3 | 1,500 |
| Medium | 1,000 | 10 | 5,000 |
| Dense | 1,000 | 50 | 25,000 |

The median execution times recorded were:

| Graph configuration | Median execution time |
|---|---:|
| Sparse | 0.000341 seconds |
| Medium | 0.000741 seconds |
| Dense | 0.002486 seconds |

### 7.4 Analysis of results

The dense graph recorded the longest execution time, while the sparse graph recorded the shortest.

Comparing the sparse and dense configurations:

\[
\frac{0.002486}{0.000341}\approx 7.29
\]

The dense graph took approximately 7.29 times longer to traverse than the sparse graph in this experiment.

This is consistent with the theoretical time complexity of BFS.

Although all three graphs contained the same number of vertices, their edge counts differed significantly.

Since BFS examines the adjacency relationships of visited vertices, increasing graph density increases the number of edges that must be examined.

The results therefore demonstrate that graph density can influence BFS execution time even when the number of vertices remains constant.

These measurements are experimental observations, not proof that every increase in edge count produces an identical proportional increase in execution time. Hardware, runtime overhead, and measurement variability can also affect the results.

## 8. Limitations

BFS has important limitations in the context of route planning:

- It does not account for edge weights when choosing a path.
- The path with the fewest edges may not be the shortest geographical route.
- Its traversal time increases as the number of vertices and edges grows.

For weighted route optimization, Dijkstra's algorithm will be implemented as another PathWise algorithm.

## 9. Conclusion

The BFS implementation establishes the foundation for graph traversal in PathWise.

Both traversal and shortest-path search were implemented and tested. The seven-test suite passed, and benchmarking experiments demonstrated how graph size and density affect traversal performance.

The experiments also provide a baseline for comparing BFS with other graph algorithms.

**Next development stage:** Implement Depth-First Search (DFS) and compare its traversal behaviour and performance with BFS.

---

*Project: PathWise – Intelligent Route Planning and Algorithm Analysis System*  
*Algorithm: Breadth-First Search (BFS)*