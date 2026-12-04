from collections import defaultdict
from src.text_processor import tokenize

def build_inverted_index(documents):
    inverted_index = defaultdict(list)

    for doc_id, content in documents.items():
        tokens = tokenize(content)
        unique_tokens = set(tokens)

        for token in unique_tokens:
            inverted_index[token].append(doc_id)

    return dict(inverted_index)


def build_positional_index(documents):
    postional_index = {}

    for doc_id, content in documents.items():
        tokens = tokenize(content)

        for position, token in enumerate(tokens):
            if token not in postional_index:
                postional_index[token] = {}

            if doc_id not in postional_index[token]:
                postional_index[token][doc_id] = []

             postional_index[token][doc_id].append(position)

    return postional_index