from src.inverted_index import (build_inverted_index, build_positional_index)
# use python -m pytest tests/test_python_file/test_inverted_index.py -v to test in root terminal


def test_build_inverted_index():
    documents = {
        'doc1': 'machine learning is useful',
        'doc2': 'machine learning is powerful',
        'doc3': 'python programming is useful'
    }

    index = build_inverted_index(documents)

    assert set(index['machine']) == {'doc1', 'doc2'}
    assert set(index['learning']) == {'doc1', 'doc2'}
    assert set(index['python']) == {'doc3'}


def test_inverted_index_does_not_duplicate_document_ids():
    documents = {
        'doc1': 'python python python programming'
    }

    index = build_inverted_index(documents)

    assert index['python'] == ['doc1']


def test_inverted_index_empty_documents():
    documents = {}

    index = build_inverted_index(documents)

    assert index == {}


def test_inverted_index_empty_document_content():
    documents = {
        'doc1': ''
    }

    index = build_inverted_index(documents)

    assert index == {}


def test_build_positional_index():
    documents = {
        'doc1': 'machine learning is useful'
    }

    index = build_positional_index(documents)

    assert index['machine']['doc1'] == [0]
    assert index['learning']['doc1'] == [1]
    assert index['useful']['doc1'] == [3]


def test_positional_index_preserves_repeated_positions():
    documents = {
        'doc1': 'python is useful and python is powerful'
    }

    index = build_positional_index(documents)

    assert index['python']['doc1'] == [0, 4]
    assert index['is']['doc1'] == [1, 5]