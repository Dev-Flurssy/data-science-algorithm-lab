# use python -m pytest tests/test_python_file/test_search_engine.py -v in the root terminal to test 
# run for all python -m pytest -v


import pytest
from src.evaluation import (precision_at_k, recall_at_k)


def test_precision_at_3():
    retrieved_docs = ['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs = {'D1', 'D2', 'D3'}

    assert precision_at_k(retrieved_docs, relevant_docs, 3) == pytest.approx(1.0)


def test_precision_at_5():
    retrieved_docs = ['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs = {'D1', 'D3', 'D5'}
    
    assert precision_at_k(retrieved_docs, relevant_docs, 3) == pytest.approx(0.67, abs=0.01)


def test_precision_at_0():
    retrieved_docs = ['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs = {'D3'}

    with pytest.raises(ValueError):
        precision_at_k(retrieved_docs, relevant_docs, 0)


def test_precision_at_neg_1():
    retrieved_docs = ['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs = {'D3', 'D4'}

    with pytest.raises(ValueError):
        precision_at_k(retrieved_docs, relevant_docs, -1)



def test_recall_at_3():
    retrieved_docs = ['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs = {'D1', 'D2', 'D4'}

    assert recall_at_k( retrieved_docs, relevant_docs, 3) == pytest.approx(0.667)

def test_recall_at_5():
    retrieved_docs = ['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs = {'D1', 'D2', 'D4' 'D7', 'D9'}

    assert recall_at_k( retrieved_docs, relevant_docs, 5) == pytest.approx(0.6)

def test_recall_at_0():
    retrieved_docs = ['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs = {'D1'}

    with pytest.raises(ValueError):
        recall_at_k( retrieved_docs, relevant_docs, 0)

def test_recall_at_neg_1():
    retrieved_docs = ['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs = {'D1'}

    with pytest.raises(ValueError):
        recall_at_k( retrieved_docs, relevant_docs, -1)

def test_recall_at_empty_relevant_docs():
    retrieved_docs = ['D1', 'D2', 'D3']
    relevant_docs = set()

    assert recall_at_k(retrieved_docs, relevant_docs, 3) == 0.0