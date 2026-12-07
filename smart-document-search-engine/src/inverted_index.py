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
    positional_index = {}

    for doc_id, content in documents.items():
        tokens = tokenize(content)

        for position, token in enumerate(tokens):
            
            if token not in positional_index:
                positional_index[token] = {}

            if doc_id not in positional_index[token]:
                positional_index[token][doc_id] = []

            positional_index[token][doc_id].append(position)

    return positional_index



def update_positional_index(positional_index, document_id, content):
    if any(document_id in postings for postings in positional_index.values()):
        raise ValueError(f'Document {document_id} already exists in the index')

    tokens = tokenize(content)

    for position, token in enumerate(tokens):
        if token not in positional_index:
            positional_index[token] = {}

        if document_id not in positional_index[token]:
            positional_index[token][document_id] = []

        positional_index[token][document_id].append(position)

    return positional_index
