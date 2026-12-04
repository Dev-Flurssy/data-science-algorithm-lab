def search_single_term(inverted_index, query):
    query = query.strip().lower()

    if not query:
        return []

    return inverted_index.get(query, [])