# PathWise
### Intelligent Route Planning and Algorithm Analysis System

PathWise is a Python-based route planning and algorithm analysis system that models geographical locations as a weighted graph. The project enables users to find routes between locations using different graph search algorithms while comparing their performance under varying graph conditions.

This project was developed as part of a **Data Structures and Algorithms (DSA)** course and focuses on practical applications of graph theory, shortest-path algorithms, performance analysis, and algorithm benchmarking.

---

## PROJECT OVERVIEW

PathWise serves two purposes:

### Route Planning System

Users can:

- Select a starting location
- Select a destination
- Choose a search algorithm
- Find a route through the network
- View the route and total travel cost

### Algorithm Analysis Platform

Users can:

- Compare multiple graph search algorithms
- Measure execution time
- Analyze explored nodes and edges
- Compare path quality
- Study how graph characteristics influence performance

---

## RESEARCH QUESTION

> How do different graph search algorithms perform when solving the same route-planning problem, and how do graph characteristics affect their efficiency?

This project investigates both theoretical and practical aspects of graph traversal and shortest-path computation.

---

## FEATURES

### Route Planning

- Weighted graph representation
- Campus-inspired geographical network
- Shortest-path computation
- Route cost calculation

### Algorithm Comparison

The system implements and compares:

- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Dijkstra's Algorithm
- A* Search Algorithm

### Performance Metrics

For each algorithm, PathWise records:

- Execution time
- Nodes explored
- Edges explored
- Path distance
- Path length
- Memory usage (where applicable)

### Experimental Features

Planned extensions include:

- Multiple route optimization criteria
- Travel-time based routing
- Cost-based routing
- Heuristic comparison for A*
- Simulated road closures
- Dynamic route recalculation
- Performance visualization dashboard

---

## PROJECT ARCHITECTURE

```text
PathWise/
│
├── src/
│   ├── graph.py
│   ├── bfs.py
│   ├── dfs.py
│   ├── dijkstra.py
│   ├── astar.py
│   ├── route_planner.py
│   ├── benchmarking.py
│   └── main.py
│
├── data/
│   ├── campus_graph.json
│   └── generated_graphs/
│
├── tests/
│   ├── test_graph.py
│   ├── test_bfs.py
│   ├── test_dfs.py
│   ├── test_dijkstra.py
│   └── test_astar.py
│
├── outputs/
│   ├── sample_routes/
│   ├── benchmark_results/
│   └── charts/
│
├── README.md
├── requirements.txt
└── report/
    └── final_report.pdf
```

---

## GRAPH MODEL

PathWise represents locations and connections using a:

- Weighted graph
- Undirected graph (initial version)
- Adjacency list representation

Example:

```python
graph = {
    'Main Gate': {
        'Library': 250,
        'Engineering Building': 400
    },

    'Library': {
        'Main Gate': 250,
        'Student Centre': 180
    }
}
```

### Why Adjacency Lists?

- Stores only existing connections
- Efficient for sparse graphs
- Easy neighbour exploration
- Works naturally with BFS, DFS, Dijkstra and A*

---

## ALGORITHMS

### Breadth-First Search (BFS)

Used for:

- Graph traversal
- Shortest path in unweighted graphs
- Algorithm comparison

Time Complexity:

```text
O(V + E)
```

### Depth-First Search (DFS)

Used for:

- Graph traversal
- Reachability analysis
- Algorithm comparison

Time Complexity:

```text
O(V + E)
```

### Dijkstra's Algorithm

Used for:

- Shortest-path computation in weighted graphs
- Optimal route generation

Priority Queue:

```python
heapq
```

Time Complexity:

```text
O((V + E) log V)
```

### A* Search

Used for:

- Heuristic-guided route planning
- Faster exploration than Dijkstra in many situations

Research Focus:

- Heuristic quality
- Route optimality
- Node exploration efficiency

---

## DATASETS

### Campus Network Dataset

A realistic location network inspired by:

- Near East University
- Buildings
- Walkways
- Roads
- Common student routes

Vertices represent locations and edges represent connections.

### Synthetic Graph Dataset

Generated graphs will be used to explore performance across:

- Small graphs
- Medium graphs
- Large graphs
- Sparse graphs
- Dense graphs

This allows controlled algorithm benchmarking.

---

## BENCHMARKING

The benchmarking module evaluates:

| Metric | Description |
|----------|-------------|
| Execution Time | Time required to find a route |
| Nodes Explored | Number of visited nodes |
| Edges Explored | Number of examined connections |
| Path Cost | Total edge weight |
| Path Length | Number of edges in the route |
| Memory Usage | Additional memory consumed |

Timing is measured using:

```python
time.perf_counter()
```

---

## TESTING

The project uses:

```bash
pytest
```

Run all tests:

```bash
pytest tests/
```

The test suite verifies:

- Graph construction
- Edge insertion
- BFS correctness
- DFS correctness
- Dijkstra correctness
- A* correctness

---

## INSTALLATION

Clone the repository:

```bash
git clone https://github.com/yourusername/pathwise.git
```

Move into the project directory:

```bash
cd pathwise
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

```bash
# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## RUNNING THE APPLICATION

Run:

```bash
python src/main.py
```

Example:

```text
Available Locations:
1. Main Gate
2. Library
3. Engineering Building
4. Cafeteria
5. Student Centre

Enter start:
Main Gate

Enter destination:
Student Centre

Choose algorithm:
1. BFS
2. DFS
3. Dijkstra
4. A*

Result:
Main Gate → Library → Student Centre

Total Distance: 430m
```

---

## LEARNING OBJECTIVES

This project demonstrates understanding of:

- Graph Theory
- Graph Modelling
- Adjacency Lists
- Graph Traversal
- Shortest-Path Algorithms
- Priority Queues
- Algorithm Analysis
- Time Complexity
- Benchmarking
- Software Testing
- Python Development

---

## FUTURE IMPROVEMENTS

- OpenStreetMap integration
- OSMnx support
- Interactive graph visualization
- GUI version of PathWise
- Directed graph support
- Live traffic simulation
- Dynamic edge weights
- Road closure simulations
- Multi-objective route planning
- Performance dashboard with charts

---

## AUTHOR

**Bisola Sodikat Alayande**

Artificial Intelligence Engineering Student  
Near East University

---

## LICENSE

This project was developed for educational and research purposes as part of a university Data Structures and Algorithms (DSA) course.