## BFS vs Dijkstra: Experimental Analysis

### Objective
To compare BFS and Dijkstra when solving point-to-point shortest-path problems on identical randomly generated weighted graphs.

### Experimental methodology
- Graph size: 1,000 vertices.
- Average degree: 3.
- Graph instances: 10 independently generated weighted graphs.
- Repetitions: 20 per algorithm per graph.
- Starting vertex: V0.
- Destination vertex: V999.
- Performance metric: Median execution time per graph.
- Route quality metrics: Number of edges and total accumulated path cost.

Both algorithms were tested on the same graph instances to ensure a fair comparison.

### Results

| Metric | BFS | Dijkstra |
|---|---:|---:|
| Average execution time | 0.357 ms | 2.109 ms |
| Average path cost | 3,008.2 | 2,309.4 |
| Average number of edges | 5.8 | 7.2 |

Dijkstra achieved an average route-cost reduction of 23.23% compared with BFS. However, its execution time was approximately 5.91 times higher.

### Findings
BFS consistently prioritised paths with fewer edges, without considering edge weights. Dijkstra considered accumulated edge weights and produced routes with lower or equal total costs compared with BFS.

The experiment demonstrates that the path with the fewest connections is not necessarily the path with the lowest total distance.

### Conclusion
BFS is suitable when the objective is to minimise the number of edges in an unweighted graph. Dijkstra is more appropriate when the objective is to minimise total travel distance or another nonnegative edge-weighted cost.

Although BFS demonstrated faster execution in this experiment, Dijkstra provided better route-cost optimisation. The choice of algorithm should therefore depend on the routing objective rather than execution speed alone.

These findings are limited to the tested graph configurations and computing environment.
