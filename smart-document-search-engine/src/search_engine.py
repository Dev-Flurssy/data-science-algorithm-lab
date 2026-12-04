def search_single_term(inverted_index, query):
    query = query.strip().lower()

    if not query:
        return []

    return inverted_index.get(query, [])


def and_search(inverted_index, query):
    terms = query.lower().split()

    if not terms:
        return []

    postings = [
        set(inverted_index.get(term, []))
        for term in terms]
    
    results = set.intersection(*postings)

    return sorted(results)