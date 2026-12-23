# PathWise — BFS vs DFS: Performance Benchmark and Analysis

## Overview

This document presents the benchmarking and performance comparison of Breadth-First Search (BFS) and Depth-First Search (DFS) in **PathWise**.

The objective was to investigate how both algorithms behave as graph size increases, using controlled experimental conditions.

Rather than relying only on theoretical complexity, this experiment measures actual execution times using generated graphs.

## 1. Experimental Objective

The experiment compares the execution performance of BFS and DFS when traversing graphs of different sizes.

The primary objective is to:

- Observe how execution time changes as the number of vertices increases.
- Compare BFS and DFS under identical graph conditions.
- Investigate whether one traversal algorithm consistently outperforms the other.
- Relate observed performance to theoretical time complexity.

The experiment focuses on complete graph traversal, not shortest-path search.

## 2. Experimental Methodology

To ensure a fair comparison, both algorithms were tested using the same generated graph for each graph size.

The following conditions were maintained:

| Parameter | Configuration |
|---|---|
| Graph representation | Adjacency list |
| Graph type | Connected, undirected graph |
| Graph weights | Generated positive weights, not used by BFS or DFS traversal |
| Target average degree | 3 |
| Starting vertex | `V0` |
| Graph sizes | 1 to 50,000 vertices |
| Warm-up | One traversal per algorithm |
| Repetitions | 20 per algorithm per graph size |
| Summary statistic | Median execution time |
| Timing function | `time.perf_counter()` |

### Graph sizes tested

```python
sizes = [
    1, 5, 10, 50, 100,
    250, 500, 750, 1000,
    2500, 5000, 7500,
    10000, 25000, 50000
]
```

This produced 15 graph-size configurations.

For each graph size:

1. A graph was generated once.
2. BFS and DFS were each executed once as warm-ups.
3. Each algorithm was benchmarked 20 times.
4. Execution times were stored separately.
5. The median execution time was calculated for each algorithm.

The graph was generated outside the timed benchmark functions.

This ensured that graph generation time did not influence traversal execution time.

## 3. Benchmarking Implementation

The existing BFS and DFS benchmark helpers were used.

### BFS benchmark

```python
def benchmark_bfs(graph, start):
    start_time = time.perf_counter()

    traversal = bfs_traversal(graph, start)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return traversal, execution_time
```

### DFS benchmark

```python
def benchmark_dfs(graph, start):
    start_time = time.perf_counter()

    traversal = dfs_traversal(graph, start)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return traversal, execution_time
```

Both functions return the traversal result and execution time.

The experiment uses the same graph and starting vertex for both algorithms, ensuring that the traversal algorithm is the primary variable being compared.

## 4. Benchmark Results

The following table presents the median execution times recorded during the experiment.

All execution times are in seconds.

| Vertices | BFS Median | DFS Median | Difference (%) |
|---:|---:|---:|---:|
| 1 | 8.000061e-07 | 6.000046e-07 | 33.333333 |
| 5 | 2.500019e-06 | 2.300018e-06 | 8.695652 |
| 10 | 7.750001e-06 | 7.349998e-06 | 5.442220 |
| 50 | 3.435003e-05 | 3.364997e-05 | 2.080429 |
| 100 | 9.260000e-05 | 8.825003e-05 | 4.929148 |
| 250 | 1.739000e-04 | 1.733999e-04 | 0.288420 |
| 500 | 3.747001e-04 | 3.721500e-04 | 0.685228 |
| 750 | 6.245000e-04 | 6.307500e-04 | 1.000799 |
| 1,000 | 8.686000e-04 | 9.146500e-04 | 5.301628 |
| 2,500 | 1.806950e-03 | 1.793350e-03 | 0.758360 |
| 5,000 | 3.338650e-03 | 3.392600e-03 | 1.615924 |
| 7,500 | 6.228200e-03 | 6.145300e-03 | 1.348999 |
| 10,000 | 5.876850e-03 | 5.825250e-03 | 0.885799 |
| 25,000 | 4.096045e-02 | 3.974920e-02 | 3.047231 |
| 50,000 | 1.091978e-01 | 1.130906e-01 | 3.564954 |

### Understanding the percentage difference

The percentage difference was calculated using:

Difference (%) = |BFS Median - DFS Median| / min(BFS Median, DFS Median) × 100

This measures the relative gap between the two recorded execution times, using the faster measurement as the reference.

A larger percentage does not necessarily mean a significant absolute time difference, particularly for very small graphs.

## 5. Performance Analysis and Observations

### 5.1 Execution time increases with graph size

The general trend shows that execution time increases as the number of vertices grows.

This is expected because larger graphs require more vertices and adjacency-list entries to be explored.

Both BFS and DFS demonstrate this general growth pattern.

There is a small non-monotonic observation in the measurements: the recorded median at 10,000 vertices is lower than the median at 7,500 vertices for both algorithms.

This highlights that empirical execution times can fluctuate rather than increase perfectly smoothly.

### 5.2 BFS and DFS have similar performance

The measured execution times of both algorithms are very close across most graph sizes.

The line chart shows that their performance curves almost overlap.

Neither algorithm consistently outperforms the other.

For example:

- At 25,000 vertices, DFS recorded a lower median execution time.
- At 50,000 vertices, BFS recorded a lower median execution time.
- At 250 vertices, their execution times were almost identical.

These observations suggest that both algorithms perform similarly when completing traversal on the same connected graph.

### 5.3 Small percentage differences

The smallest recorded percentage difference was approximately 0.29% at 250 vertices.

The largest was approximately 33.33% at one vertex.

However, at one vertex, both absolute execution times were extremely small.

This demonstrates why percentage differences should be interpreted alongside actual execution times.

## 6. Theoretical Complexity Comparison

Both algorithms use an adjacency-list representation.

| Algorithm | Time Complexity | Auxiliary Space |
|---|---|---|
| BFS | O(V + E) | O(V) |
| DFS | O(V + E) | O(V) |

### Why do they have the same time complexity?

Although BFS and DFS use different data structures, both algorithms:

- Visit each reachable vertex at most once.
- Examine the adjacency-list entries of visited vertices.
- Maintain a record of visited vertices.

BFS uses a queue to explore vertices in FIFO order.

DFS uses a stack to explore vertices in LIFO order.

For an adjacency-list graph, both therefore have O(V + E) time complexity.

### Why did their execution times differ?

Theoretical complexity describes how an algorithm's resource requirements grow as input size increases.

Actual execution time can be influenced by:

- Data structure operations.
- Python interpreter overhead.
- Memory allocation.
- CPU scheduling.
- Background processes.
- Operating system activity.
- Measurement noise.

Therefore, a lower measured execution time at one graph size does not establish that an algorithm has better asymptotic complexity.

## 7. Visualisation

Two performance charts were created.

### Linear-scale chart

The initial chart used ordinary linear axes.

It showed the general increase in execution time but made the smaller graph sizes difficult to distinguish because the largest graph sizes dominated the scale.

### Logarithmic-scale chart

A second chart used logarithmic scales on both axes.

This made it easier to observe the performance trend across the different graph sizes.

The two algorithm curves remained very close, reinforcing the observation that their measured traversal performance was similar.

The logarithmic scale changes the presentation of the data, not the underlying execution-time measurements.

## 8. Limitations and Possible Improvements

Although the experiment provides useful initial findings, several limitations should be acknowledged.

**1. One generated graph per size**

Only one randomly generated graph was used for each graph size.

Different graph structures could produce different traversal timings.

**2. Reproducibility**

A fixed random seed was not recorded for the experiment.

Using and documenting random seeds would make the exact graph instances reproducible.

**3. Hardware and environment**

Execution times depend on the machine, Python version, operating system, and other running processes.

These details should be recorded in future benchmark reports.

**4. Repetition count**

Twenty repetitions and median calculations help reduce the influence of individual timing outliers, but do not eliminate all environmental noise.

**5. One graph density**

The experiment used a target average degree of 3.

Additional experiments with medium and dense graphs would provide a broader understanding of how graph density influences traversal performance.

**6. Complete traversal only**

The experiment measures complete traversal from the starting vertex.

It does not compare the algorithms when searching for a specific destination and terminating early.

### Future improvements

For stronger benchmarking:

- Test multiple independently generated graphs per size.
- Record random seeds.
- Include different graph densities.
- Record machine specifications and Python version.
- Report timing variability alongside medians.
- Conduct separate experiments for destination-based searches.

## 9. Conclusion

The experiment successfully compared BFS and DFS across 15 graph sizes, from 1 to 50,000 vertices.

Both algorithms were tested under controlled conditions:

- The same graph was used for each comparison.
- The same starting vertex was used.
- Both algorithms received one warm-up traversal.
- Each algorithm was benchmarked 20 times per graph size.
- Median execution times were used for analysis.

The results show that both algorithms exhibit similar performance when performing complete traversal on the generated connected graphs.

Neither algorithm consistently outperformed the other.

These findings are consistent with their shared theoretical time complexity of O(V + E) when using an adjacency-list representation.

The experiment also demonstrates the importance of controlled benchmarking, repeated measurements, median calculations, visualisation, and careful interpretation of empirical results.

With BFS and DFS implemented, tested, benchmarked, and analysed, PathWise is ready to progress to its next major milestone: **Dijkstra's algorithm**.

Unlike BFS and DFS traversal, Dijkstra will introduce weighted shortest-path routing, allowing PathWise to identify routes based on total accumulated edge weight rather than simply exploring vertices.