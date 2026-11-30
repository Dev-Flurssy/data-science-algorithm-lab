def linear_search(documents, query):
    results = []
    query = str(query).strip().lower()
    
    if not query:
        return results

    for file_id, content in documents.items():
        content = content.lower()

        if query in content:
            results.append(file_id)
    
    return results