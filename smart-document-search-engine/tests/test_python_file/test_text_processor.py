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


def test_normalize_text_empty_string():
    result = normalize_text('')
    assert result == ''


def test_tokenize_splits_words():
    result = tokenize('Machine learning is interesting')
    assert result == ['machine', 'learning', 'is', 'interesting']


def test_tokenize_normalizes_before_splitting():
    result = tokenize('PYTHON, JavaScript!   HTML')
    assert result == ['python', 'javascript', 'html']


def test_tokenize_empty_string():
    result = tokenize('')
    assert result == []
