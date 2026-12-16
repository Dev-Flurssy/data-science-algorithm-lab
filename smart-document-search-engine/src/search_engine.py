import math
from collections import Counter

def search_single_term(inverted_index, query):
    query = query.strip().lower()

    if not query:
        return []

    return inverted_index.get(query, [])



def and_search(inverted_index, query):
    terms = tokenize(query)

    if not terms:
        return []

    postings = [
        set(inverted_index.get(term, []))
        for term in terms
    ]

    results = set.intersection(*postings)
    return sorted(results)


def or_search(inverted_index, query):
    terms = tokenize(query)

    if not terms:
        return []

    results = set()

    for term in terms:
        results.update(inverted_index.get(term, []))

    return sorted(results)


from src.text_processor import tokenize

def search_phrase(positional_index, query):
    
    terms = tokenize(query)
    if not terms:
        return []

    first_postings = positional_index.get(terms[0], {})
    if not first_postings:
        return []

    results = []

    for doc_id, first_position in first_postings.items():
        for start_position in first_position:
            phrase_found = True

            for offset, term in enumerate(terms[1:], start=1):
                term_postings = positional_index.get(term, {})
                positions = term_postings.get(doc_id, [])

                if start_position + offset not in positions:
                    phrase_found = False
                    break

            if phrase_found:
                results.append(doc_id)
                break

    return sorted(results)



def search_phrase_linear(documents, query):
    terms = tokenize(query)

    if not terms:
        return []

    results = []

    for doc_id, content in documents.items():
        tokens = tokenize(content)

        for i in range(len(tokens) - len(terms) + 1):

            if tokens[i:i + len(terms)] == terms:
                results.append(doc_id)
                break

    return results



def search_ranked(documents, query):
    query_terms = tokenize(query)

    if not query_terms:
        return []

    results = []

    for document_id, content in documents.items():
        document_tokens = tokenize(content)

        score = sum(
            document_tokens.count(term)
            for term in set(query_terms)
        )

        if score > 0:
            results.append((document_id, score))

    results.sort(key=lambda item: (-item[1], item[0]))

    return results


def search_tfidf(documents, query):
    query_terms = set(tokenize(query))

    if not query_terms or not documents:
        return []

    results = []

    tokenized_docs = {
        doc_id: tokenize(content)
        for doc_id, content in documents.items()
    }

    # Calculate document frequency
    doc_frequency = Counter(
        term
        for tokens in tokenized_docs.values()
        for term in set(tokens)
    )

    total_docs = len(tokenized_docs)

    
    # Calculate TF-IDF scores
    for document_id, tokens in tokenized_docs.items():
        term_counts = Counter(tokens)
        score = 0.0

        for term in query_terms:
            tf = term_counts.get(term, 0)

            if tf > 0:
                df = doc_frequency[term]
                idf = math.log(
                    (total_docs + 1) / (df + 1)
                ) + 1

                score += tf * idf

        if score > 0:
            results.append((document_id, score))

    results.sort(key=lambda item: (-item[1], item[0]))

    return results



def search_normalized_tfidf(documents, query):
    query_terms = set(tokenize(query))

    if not query_terms or not documents:
        return []

    results = []

    tokenized_docs = {
        doc_id: tokenize(content)
        for doc_id, content in documents.items()
    }

    doc_frequency = Counter(
        term
        for tokens in tokenized_docs.values()
        for term in set(tokens)
    )

    for document_id, tokens in tokenized_docs.items():
        document_length = len(tokens)

        if document_length == 0:
            continue

        term_counts = Counter(tokens)
        score = 0.0

        for term in query_terms:
            tf = term_counts.get(term, 0) / document_length

            df = doc_frequency[term]
            idf = math.log(
                (len(tokenized_docs) + 1) / (df + 1)
            ) + 1

            score += tf * idf

        if score > 0:
            results.append((document_id, score))

    results.sort(key=lambda item: (-item[1], item[0]))

    return results



def search_bm25(documents, query, k1=1.5, b=0.75):
    query_terms = set(tokenize(query))

    if not query_terms or not documents:
        return []

    results = []

    tokenized_docs = {
        doc_id: tokenize(content)
        for doc_id, content in documents.items()
    }

    total_docs = len(tokenized_docs)

    doc_frequency = Counter(
        term
        for tokens in tokenized_docs.values()
        for term in set(tokens)
    )

    average_doc_length = sum(
        len(tokens)
        for tokens in tokenized_docs.values()
    ) / total_docs

    if average_doc_length == 0:
        return []

    for document_id, tokens in tokenized_docs.items():
        document_length = len(tokens)
        term_counts = Counter(tokens)
        score = 0.0

        for term in query_terms:
            tf = term_counts.get(term, 0)

            if tf == 0:
                continue

            df = doc_frequency[term]

            idf = math.log(
                1 + (total_docs - df + 0.5) / (df + 0.5)
            )

            length_normalization = (
                1 - b + b * (document_length / average_doc_length)
            )

            tf_weight = (
                tf * (k1 + 1)
            ) / (
                tf + k1 * length_normalization
            )

            score += idf * tf_weight

        if score > 0:
            results.append((document_id, score))

    results.sort(key=lambda item: (-item[1], item[0]))

    return results



def prepare_corpus(documents):

    if not documents:
        return {}

    tokenized_docs = {
        doc_id: tokenize(content)
        for doc_id, content in documents.items()
    }

    term_frequencies = {
        doc_id: Counter(tokens)
        for doc_id, tokens in tokenized_docs.items()
    }

    doc_frequency = Counter(
        term
        for tokens in tokenized_docs.values()
        for term in set(tokens)
    )

    document_lengths = {
        doc_id: len(tokens)
        for doc_id, tokens in tokenized_docs.items()
    }

    total_docs = len(tokenized_docs)

    average_doc_length = sum(
        len(tokens)
        for tokens in tokenized_docs.values()
    ) / total_docs

    return {
        'tokenized_docs': tokenized_docs,
        'term_frequencies': term_frequencies,
        'doc_frequency': doc_frequency,
        'document_lengths': document_lengths,
        'total_docs': total_docs,
        'average_doc_length': average_doc_length
    }

    

def search_tfidf_prepared(prepared_corpus, query):

    query_terms = set(tokenize(query))

    if not prepared_corpus or not query_terms:
        return []

    results = []

    tokenized_docs = prepared_corpus['tokenized_docs']
    term_frequencies = prepared_corpus['term_frequencies']
    doc_frequency = prepared_corpus['doc_frequency']
    total_docs = prepared_corpus['total_docs']

    for document_id, tokens in tokenized_docs.items():

        term_counts = term_frequencies[document_id]
        score = 0.0

        for term in query_terms:
            tf = term_counts.get(term, 0)

            if tf > 0:
                df = doc_frequency[term]

                idf = math.log(
                    (total_docs + 1) / (df + 1)
                ) + 1

                score += tf * idf

        if score > 0:
            results.append((document_id, score))

    results.sort(key=lambda item: (-item[1], item[0]))

    return results


   

    
    
