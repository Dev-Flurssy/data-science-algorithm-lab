
# Positional Inverted Index – Analysis

## 1. Objective
Implement exact phrase searching using word positions.

## 2. Positional Index Structure
Each term maps to document IDs and the positions where the term occurs.

## 3. Phrase Search
A phrase matches when all its terms occur consecutively and in the correct order.

## 4. Linear vs Indexed Search

| Metric | Linear Search | Indexed Search |
|---|---|---|
| Approach | Scan documents | Use positional index |
| Repeated text processing | Yes | No |
| Index construction | Not required | Required |
| Query performance | Record benchmark | Record benchmark |

## 5. Benchmark Results
- Dataset size: 12 documents
- Query: machine learning
- Repetitions: 5
- Runs per repetition: 1000

- Linear Search
  Linear Best Time: 2.200134 seconds
  Per Query: 2.200134 ms

- Indexed Search
  Indexed Best Time: 0.008095 seconds
  Per Query: 0.008095 ms

- Indexed search speedup: 271.81x

## 6. Observations
Indexed Search was faster with time of 0.008095 seconds
it is 271.81x faster than Linear Search

## 7. Limitations
- Small dataset.
- Index requires additional memory.
- Index must be updated when documents change.
