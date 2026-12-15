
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


def mean_reciprocal_rank(retrieved_results, relevant_results):
    if len(retrieved_results) != len(relevant_results):
        raise ValueError('Both lists must have the same length')

    if not retrieved_results:
        return 0.0

    reciprocal_ranks = []

    for ret_doc, rel_doc in zip(retrieved_results, relevant_results):
        rr = reciprocal_rank(ret_doc, rel_doc)
        reciprocal_ranks.append(rr)

    mean = sum(reciprocal_ranks) / len(reciprocal_ranks)

    return mean
        
    # 1. Loop thr+ugh each query's retrieved results
    # 2. Calculate RR using reciprocal_rank()
    # 3. Append each RR to reciprocal_ranks

    # 4. Calculate and return the mean