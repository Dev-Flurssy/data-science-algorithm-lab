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
    