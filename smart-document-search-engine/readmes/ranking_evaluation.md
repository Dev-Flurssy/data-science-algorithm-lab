# Ranking Evaluation

## Dataset

The evaluation was conducted using a collection of six educational documents covering programming and computer science topics.

## Queries

Four queries were used to evaluate ranking performance:

1. Python programming
2. Data structures
3. Machine learning
4. Algorithms

## Relevance Judgements

Relevant documents were manually assigned for each query based on document content and topic coverage. These relevance labels were used as the ground truth for evaluation.

## Evaluation Metrics

The following information retrieval metrics were used:

- **Precision@3**: Percentage of retrieved documents in the top three results that are relevant.
- **Recall@3**: Percentage of all relevant documents retrieved within the top three results.
- **Mean Reciprocal Rank (MRR)**: Average reciprocal rank of the first relevant document across all queries.

---

## Results

| Algorithm | Average Precision@3 | Average Recall@3 | Average MRR |
|------------|-------------------|------------------|-------------|
| TF | 83.33% | 91.67% | 100% |
| TF-IDF | 83.33% | 91.67% | 100% |
| Normalized TF-IDF | 91.67% | 100% | 100% |
| BM25 | 91.67% | 100% | 100% |

---

## Interpretation of Results

### TF and TF-IDF

Both algorithms achieved identical evaluation scores. Although TF-IDF adjusts term importance based on inverse document frequency, this modification did not produce measurable improvements over basic term frequency in this experimental collection.

### Normalized TF-IDF

Normalized TF-IDF achieved higher precision and perfect recall. By normalizing term frequencies according to document length, it was able to rank relevant documents more effectively within the collection.

### BM25

BM25 matched Normalized TF-IDF across all evaluation metrics. Its ranking strategy combines term-frequency saturation, inverse document frequency, and document-length normalization, making it a more sophisticated retrieval model.

### Important Observation

Although BM25 and Normalized TF-IDF achieved identical Precision@3, Recall@3, and MRR values, this does not necessarily mean they produced identical rankings. Evaluation metrics capture specific aspects of retrieval effectiveness and may not reflect all ranking-order differences between algorithms.

---

## Conclusion

In this experimental collection, Normalized TF-IDF and BM25 achieved the strongest overall Precision@3 and Recall@3 results. BM25 provided competitive performance while incorporating term-frequency saturation and document-length normalization. However, the small dataset and limited query set mean that further evaluation on a larger and more diverse corpus is necessary before drawing general conclusions.

---

## Limitations

Several factors limit the generalizability of these results:

- Small corpus consisting of only six documents.
- Limited evaluation set of four queries.
- Manually assigned relevance judgements.
- Narrow subject coverage focused on educational content.
- Metrics evaluated only the top three ranked documents.

Future work should evaluate these ranking methods on larger and more diverse document collections with a broader range of queries and relevance assessments.