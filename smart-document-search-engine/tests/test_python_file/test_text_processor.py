from src.text_processor import normalize_text, tokenize

def text_normalize_lowercase():
    result = normalize_text('HELLO WORLD')
    assert result == 'h'