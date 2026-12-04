
# Linear Search – Performance Analysis

## 1. Algorithm
Linear search examines document contents one by one until all documents have been checked.

## 2. Implementation
Python dictionary iteration and substring matching.

## 3. Time Complexity
The algorithm scans all document contents.
For fixed-length queries, practical performance is approximately O(T), 
where T is total text size.

## 4. Space Complexity
O(K) additional space for K matching document IDs.

## 5. Benchmark Results
Query: Python
Total time: 0.054575 seconds
Average execution: 0.054575 ms

Query: machine learning
Total time: 0.053557 seconds
Average execution: 0.053557 ms

Query: algorithm
Total time: 0.053032 seconds
Average execution: 0.053032 ms

Query: quantum computing
Total time: 0.057646 seconds
Average execution: 0.057646 ms

## 6. Limitations
- Repeatedly scans document contents.
- Becomes expensive as the document collection grows.
- Does not maintain a reusable search index.

## 7. Proposed Improvement
Implement an inverted index to map terms to document IDs.
