import pytest
import math
from collections import Counter
from src.inverted_index import (build_inverted_index, build_positional_index)
from src.search_engine import (search_single_term, and_search, or_search, search_phrase, search_phrase_linear, search_ranked, search_tfidf, search_bm25)
# use python -m pytest tests/test_python_file/test_search_engine.py -v in the root terminal to test 
# run for all python -m pytest -v


@pytest.fixture
def sample_documents():
    return{
        'D1': 'machine learning is interesting',
        'D2': 'machine systems support learning',
        'D3': 'learning about machine technology',
        'D4': 'python programming is useful'
    }


@pytest.fixture
def indexes(sample_documents):
    inverted_index = build_inverted_index(sample_documents)
    positional_index = build_positional_index(sample_documents)

    return inverted_index, positional_index


def test_single_term_search(indexes):
    inverted_index, _ = indexes

    assert set(search_single_term(inverted_index, 'machine')) == {'D1', 'D2', 'D3'}


def test_single_term_search_missing_word(indexes):
    inverted_index, _ = indexes

    assert search_single_term(inverted_index, 'quantum') == []


def test_single_term_search_empty_query(indexes):
    inverted_index, _ = indexes

    assert search_single_term(inverted_index, '') == []


def test_and_search(indexes):
    inverted_index, _ = indexes

    assert and_search(inverted_index, 'machine learning') == ['D1', 'D2', 'D3']


def test_or_search(indexes):
    inverted_index, _ = indexes

    assert or_search(inverted_index, 'machine python') == ['D1', 'D2', 'D3', 'D4']


def test_and_search_normalizes_punctuation(indexes):
    inverted_index, _ = indexes

    assert and_search(inverted_index, 'MACHINE, LEARNING!') == ['D1', 'D2', 'D3']


def test_or_search_normalizes_punctuation(indexes):
    inverted_index, _ = indexes

    assert or_search(inverted_index, 'MACHINE, PYTHON!') == ['D1', 'D2', 'D3', 'D4']


def test_phrase_search(indexes):
    _, positional_index = indexes

    assert search_phrase(positional_index, 'machine learning') == ['D1']


def test_phrase_search_reverse_order(indexes):
    _, positional_index = indexes

    assert search_phrase(positional_index, 'learning machine') == []


def test_phrase_search_missing_phrase(indexes):
    _, positional_index = indexes

    assert search_phrase(positional_index, 'quantum computing') == []


def test_phrase_search_empty_query(indexes):
    _, positional_index = indexes

    assert search_phrase(positional_index, '') == []


def test_linear_phrase_search(sample_documents):
    assert search_phrase_linear(sample_documents, 'machine learning') == ['D1']


def test_indexed_and_linear_phrase_search_agree(sample_documents):
    inverted_index = build_positional_index(sample_documents)

    queries = [
        'machine learning',
        'learning machine',
        'python programming',
        'quantum computing'
    ]

    for query in queries:
        indexed_results = search_phrase(inverted_index, query)
        linear_results = search_phrase_linear(sample_documents, query)

        assert set(indexed_results) == set(linear_results)


def test_and_search_repeated_query_terms(indexes):
    inverted_index, _ = indexes

    assert and_search(inverted_index, 'machine machine') == ['D1', 'D2', 'D3']


def test_or_search_repeated_query_terms(indexes):
    inverted_index, _ = indexes

    assert or_search(inverted_index, 'machine machine') == ['D1', 'D2', 'D3']


def test_phrase_search_repeated_words():
    documents = {
        'D1': 'python python programming',
        'D2': 'python programming python'
    }

    positional_index = build_positional_index(documents)

    assert search_phrase(positional_index, 'python python') == ['D1']


def test_phrase_search_extra_whitespace():
    documents = {
        'D1': 'machine learning is useful'
    }

    positional_index = build_positional_index(documents)

    assert search_phrase(positional_index, '  machine   learning  ') == ['D1']
 

def test_phrase_search_case_insensitive():
    documents = {
        'D1': 'Machine Learning is useful'
    }

    positional_index = build_positional_index(documents)

    assert search_phrase(positional_index, 'MACHINE LEARNING') == ['D1']



def test_search_ranked_orders_by_frequency():
    documents = {
        'D1': 'python is useful',
        'D2': 'python python programming',
        'D3': 'python python python programming python'
    }

    results = search_ranked(documents, 'python')

    assert results == [
        ('D3', 4),
        ('D2', 2),
        ('D1', 1)
    ]


def test_search_ranked_multiple_terms():
    documents = {
        'D1': 'machine learning machine',
        'D2': 'machine learning learning learning',
        'D3': 'machine computing'
    }

    results = search_ranked(documents, 'machine learning')

    assert results == [
        ('D2', 4),
        ('D1', 3),
        ('D3', 1)
    ]


def test_search_ranked_missing_query():
    documents = {
        'D1': 'python programming',
        'D2': 'machine learning'
    }

    assert search_ranked(documents, 'quantum') == []


def test_search_ranked_empty_query():
    documents = {
        'D1': 'python programming'
    }

    assert search_ranked(documents, '') == []


def test_search_tfidf_prioritizes_rare_terms():
    documents = {
        'D1': 'python neural',
        'D2': 'python programming',
        'D3': 'python programming',
        'D4': 'python programming'
    }

    results = search_tfidf(documents, 'python neural')
    assert results[0][0] == 'D1'


def test_search_tfidf_missing_query():
    documents = {
        'D1': 'python programming',
        'D2': 'machine learning'
    }

    assert search_tfidf(documents, 'quantum') == []


def test_search_tfidf_empty_query():
    documents = {
        'D1': 'python programming'
    }

    assert search_tfidf(documents, '') == []


def test_search_tfidf_empty_documents():
    assert search_tfidf({}, 'python') == []


def test_search_tfidf_repeated_query_term():
    documents = {
        'D1': 'python programming',
        'D2': 'python python programming'
    }

    normal_query = search_tfidf(documents, 'python')
    repeated_query = search_tfidf(documents, 'python python')

    assert normal_query == repeated_query

    

def test_search_bm25_returns_ranked_results():
    documents = {
        'D1': 'python machine learning',
        'D2': 'python python programming',
        'D3': 'python machine learning python',
        'D4': 'neural networks and deep learning'
    }

    results = search_bm25(documents, 'python learning')

    assert [doc_id for doc_id, score in results] == [
        'D3', 'D1', 'D2', 'D4'
    ]


def test_search_bm25_empty_query():
    documents = {
        'D1': 'python programming'
    }

    assert search_bm25(documents, '') == []


def test_search_bm25_empty_documents():
    assert search_bm25({}, 'python') == []


def test_search_bm25_no_matching_terms():
    documents = {
        'D1': 'python programming',
        'D2': 'machine learning'
    }

    assert search_bm25(documents, 'quantum') == []


def test_search_bm25_all_empty_documents():
    documents = {
        'D1': '',
        'D2': '   '
    }

    assert search_bm25(documents, 'python') == []
