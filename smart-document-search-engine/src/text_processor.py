import re

def normalize_text(text):
    text = text.lower()

    text = re.sub(r'[^\w\s]', ' ',  text)
    text = re.sub(r'\s+', ' ', text).strip()

    return text


def tokenize(text):
    normalized_text = normalize_text(text)

    tokens = normalized_text.split()
    return tokens