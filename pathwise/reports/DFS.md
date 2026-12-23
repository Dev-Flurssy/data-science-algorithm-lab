# PathWise — Depth-First Search (DFS)

## Overview

This document covers the implementation, testing, complexity analysis, and benchmarking of the Depth-First Search (DFS) algorithm in **PathWise**, an intelligent route-planning and algorithm-analysis system.

PathWise is being developed in Python, initially as a command-line application. The project aims to implement, test, compare, and benchmark graph algorithms using a campus-inspired network and generated graphs.

## 1. Understanding DFS

Depth-First Search (DFS) is a graph traversal algorithm that explores one path as deeply as possible before backtracking to explore other available paths.

Unlike BFS, which uses a queue (FIFO — First In, First Out), DFS uses a stack (LIFO — Last In, First Out).

The implementation uses three main data structures:

- **Stack:** Stores vertices waiting to be explored.
- **Visited set:** Keeps track of vertices already discovered to prevent duplicates and repeated exploration.
- **Traversal list:** Records the order in which vertices are visited.

DFS does not guarantee the shortest path between two vertices.

## 2. Implementation

The iterative DFS implementation is contained in `algorithms/dfs.py`.

```python
def dfs_traversal(graph, start):
    if not graph:
        raise ValueError('Please insert a Graph')

    if start not in graph:
        raise ValueError('Starting vertex does not exist in Graph')

    stack = []
    visited = set()
    traversal = []

    stack.append(start)
    visited.add(start)

    while stack:
        current = stack.pop()
        traversal.append(current)

        for neighbor in graph[current]:
            if neighbor not in visited:
                stack.append(neighbor)
                visited.add(neighbor)

    return traversal
```

### Key implementation decisions

**1. Iterative implementation**

An explicit Python list is used as a stack instead of recursive function calls. This provides direct control over the traversal process.

**2. Marking vertices as visited when pushing**

A vertex is marked as visited immediately after being added to the stack. This prevents multiple vertices from adding the same neighbour to the stack before it is processed.

**3. LIFO behaviour**

The `append()` method adds vertices to the stack, while `pop()` removes the most recently added vertex.

**4. Backtracking**

When a vertex has no unvisited neighbours, DFS naturally returns to another pending vertex by popping the next item from the stack.

## 3. Execution on the Campus Graph

DFS was tested using the PathWise campus graph, starting from `University Main Gate`.

The traversal produced:

```python
[
    'University Main Gate',
    'University Library',
    'Sports Complex',
    'Main Bus Stop',
    'Accommodation Area',
    'Engineering Building',
    'Law Faculty',
    'Administration Building',
    'Mosque',
    'Shopping Mall'
]
```

**Results:**
- Vertices visited: 10
- Total vertices: 10

All vertices were successfully visited.

The traversal order depends on the order in which neighbours are stored in the adjacency list. Changing the neighbour insertion order can produce a different valid DFS traversal.

## 4. Edge Cases and Validation

Several edge cases were considered to ensure the implementation behaves correctly.

| Scenario | Expected behaviour |
|---|---|
| Isolated vertex | Visits the starting vertex |
| Disconnected graph | Visits only the component reachable from the starting vertex |
| Invalid starting vertex | Raises `ValueError` |
| Empty graph | Raises `ValueError` |
| Cyclic graph | Visits each reachable vertex once |

### Important observations

- An isolated vertex is valid and should not produce an error.
- A disconnected graph does not mean traversal has failed. DFS explores the connected component containing the starting vertex.
- The visited set prevents infinite revisiting in cyclic graphs.
- An empty graph and an invalid starting vertex are rejected through input validation.

## 5. Unit Testing

The implementation was tested using `pytest`.

Test file: `tests/test_dfs.py`

| Test | Description | Result |
|---|---|---|
| `test_dfs_isolated_vertex` | Tests traversal of an isolated vertex | Passed |
| `test_dfs_disconnected_graph` | Tests traversal on a disconnected graph | Passed |
| `test_dfs_invalid_start` | Tests invalid starting vertex validation | Passed |
| `test_dfs_empty_graph` | Tests empty graph validation | Passed |
| `test_dfs_cycle` | Tests cycle handling and duplicate prevention | Passed |

**Final test result: 5 passed.**

Run the tests using:

```bash
python -m pytest tests/test_dfs.py -v
```

## 6. Complexity Analysis

The graph is represented using an adjacency list.

### Time Complexity: O(V + E)

Where:

- V represents the number of vertices.
- E represents the number of edges.

The algorithm visits each reachable vertex at most once and examines its adjacency-list entries.

Therefore, the overall time complexity is:

**O(V + E)**

### Auxiliary Space Complexity: O(V)

The implementation uses three additional data structures:

| Data structure | Space complexity |
|---|---|
| Stack | O(V) |
| Visited set | O(V) |
| Traversal list | O(V) |

Combining them:

O(V) + O(V) + O(V) = O(3V)

Ignoring constant factors:

**O(V)**

This is the auxiliary space complexity, excluding the graph's own storage.

The adjacency-list graph representation requires O(V + E) space.

## 7. Benchmarking DFS

A benchmarking helper was implemented using Python's `time.perf_counter()`.

```python
import time

def benchmark_dfs(graph, start):
    start_time = time.perf_counter()

    traversal = dfs_traversal(graph, start)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return traversal, execution_time
```

The function measures the execution time of DFS traversal and returns:

- The traversal result.
- The execution time in seconds.

Graph generation is kept outside the timed section so that the benchmark measures traversal rather than graph construction.

An initial check using the 10-vertex campus graph returned all 10 vertices, with an example execution time of approximately `1.43e-05` seconds.

This was a single timing check, not a statistically reliable benchmark.

## 8. Conclusion

The iterative DFS algorithm has been successfully implemented and tested.

The implementation demonstrates:

- Effective use of a stack for depth-first exploration.
- Correct handling of cycles through a visited set.
- Proper handling of isolated and disconnected vertices.
- Input validation for empty graphs and invalid starting vertices.
- An understanding of DFS time and auxiliary space complexity.

All five DFS tests passed.

DFS is now implemented and ready for integration into the broader PathWise algorithm comparison.

The next development milestone is Dijkstra's algorithm, which will introduce weighted shortest-path routing.