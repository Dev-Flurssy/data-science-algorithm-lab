
def precision_at_k(retrieved_docs, relevant_docs, k):
    if k <= 0:
        raise ValueError('k must be greater than 0')

    top_k = retrieved_docs[:k]

    relevant_count = sum(
        doc_id in relevant_docs
        for doc_id in top_k
    )

    precision = float(relevant_count / k)
    return precision



def recall_at_k(retrieved_docs, relevant_docs, k):
    if k <= 0:
        raise ValueError('k must be greater than 0')

    if not retrieved_docs or not relevant_docs:
        return 0.0

    top_k = retrieved_docs[:k]

    relevant_count = sum(
        doc_id in relevant_docs
        for doc_id in top_k
    )

    recall = relevant_count / len(relevant_docs)

    return recall


def reciprocal_rank(retrieved_docs, relevant_docs):

    if not retrieved_docs or not relevant_docs:
        return 0.0

    for rank, doc_id in enumerate(retrieved_docs, start=1):
        if doc_id in relevant_docs:
            rr = (1 / rank)
            return rr

    return 0.0
        