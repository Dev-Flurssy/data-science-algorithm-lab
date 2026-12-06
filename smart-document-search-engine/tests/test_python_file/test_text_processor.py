from src.text_processor import normalize_text, tokenize


def test_normalize_text_lowercase():
    result = normalize_text('HELLO WORLD')
    assert result == 'hello world'


def test_normalize_text_removes_punctuation():
    result = normalize_text('Hello, World!')
    assert result == 'hello world'


def test_normalize_text_removes_extra_spaces():
    result = normalize_text('  Hello     World  ')
    assert result == 'hello world'
