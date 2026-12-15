# python -m pytest tests/test_python_file/test_evaluation.py -v 
# run for all python -m pytest -v


import pytest
from src.evaluation import (precision_at_k, recall_at_k, reciprocal_rank)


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

    assert recall_at_k(retrieved_docs, relevant_docs, 3) == pytest.approx(0.667, abs=0.01)

def test_recall_at_5():
    retrieved_docs = ['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs = {'D1', 'D2', 'D4', 'D7', 'D9'}

    assert recall_at_k(retrieved_docs, relevant_docs, 5) == pytest.approx(0.6)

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



def test_reciprocal_rank_at_1():
    retrieved_docs =['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs  = {'D1', 'D3'}

    assert reciprocal_rank(retrieved_docs, relevant_docs) == pytest.approx(1.0)


def test_reciprocal_rank_at_2():
    retrieved_docs =['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs  = {'D2', 'D4'}

    assert reciprocal_rank(retrieved_docs, relevant_docs) == pytest.approx(0.5)


def test_reciprocal_rank_at_4():
    retrieved_docs =['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs  = {'D4'}

    assert reciprocal_rank(retrieved_docs, relevant_docs) == pytest.approx(0.25)

def test_reciprocal_rank_at_empty_relevant_docs():
    retrieved_docs = ['D1', 'D2', 'D3']
    relevant_docs = set()

    assert reciprocal_rank(retrieved_docs, relevant_docs) == 0.0


def test_reciprocal_rank_at_no_relevant_docs():
    retrieved_docs =['D1', 'D2', 'D3', 'D4', 'D5']
    relevant_docs  = {'D7'}

    assert reciprocal_rank(retrieved_docs, relevant_docs) == 0.0


def test_reciprocal_rank_at_empty_retrieved_docs():
    retrieved_docs = []
    relevant_docs = {'D2', 'D4'}

    assert reciprocal_rank(retrieved_docs, relevant_docs) == 0.0


def test_reciprocal_rank_at_empty_retrieved_and_relevant_docs():
    retrieved_docs = []
    relevant_docs = set()

    assert reciprocal_rank(retrieved_docs, relevant_docs) == 0.0


def test_mean_reciprocal_rank():
    retrieved_results = [
        ['D1', 'D2', 'D3'],
        ['D4', 'D5', 'D6'],
        ['D7', 'D8', 'D9'],
        ['D10', 'D11', 'D12']
    ]

    relevant_results = [
        {'D2'},
        {'D4'},
        {'D9'},
        {'D15'}
    ]

    assert mean_reciprocal_rank( retrieved_results, relevant_results) == pytest.approx(0.4583333333)



def test_mean_reciprocal_rank():
    retrieved_results = [
        ['D1', 'D2', 'D3'],
        ['D4', 'D5', 'D6'],
        ['D7', 'D8', 'D9'],
        ['D10', 'D11', 'D12']
    ]

    relevant_results = [
        {'D2'},
        {'D4'},
        {'D9'},
        {'D15'}
    ]

    assert mean_reciprocal_rank(retrieved_results, relevant_results) == pytest.approx(0.4583333333)


def test_mean_reciprocal_rank_at_1():
    retrieved_results = [
        ['D1', 'D2', 'D3'],
        ['D4', 'D5', 'D6'],
        ['D7', 'D8', 'D9'],
        ['D10', 'D11', 'D12']
    ]

    relevant_results = [
        {'D1'},
        {'D4'},
        {'D7'},
        {'D10'}
    ]

    assert mean_reciprocal_rank(retrieved_results, relevant_results) == pytest.approx(1.0)


def test_mean_reciprocal_rank_at_no_queries():
    retrieved_results = [
        ['D1', 'D2', 'D3'],
        ['D4', 'D5', 'D6'],
        ['D7', 'D8', 'D9'],
        ['D10', 'D11', 'D12']
    ]

    relevant_results = [
        {},
        {},
        {},
        {}
    ]

    assert mean_reciprocal_rank(retrieved_results, relevant_results) == 0.0



def test_mean_reciprocal_rank_at_mismatched_queries():
    retrieved_results = [
        ['D1', 'D2', 'D3'],
        ['D4', 'D5', 'D6'],
        ['D7', 'D8', 'D9'],
        ['D10', 'D11', 'D12']
    ]

    relevant_results = [
        {'D1'},
        {'D4'},
    ]

    with pytest.raises(ValueError):
        mean_reciprocal_rank(retrieved_results, relevant_results) 


def test_mean_reciprocal_rank_at_no_doc():
    retrieved_results = [
        ['D1', 'D2', 'D3'],
        ['D4', 'D5', 'D6'],
        ['D7', 'D8', 'D9'],
        ['D10', 'D11', 'D12']
    ]

    relevant_results = [
        {'D5'},
        {'D7'},
        {'D10'},
        {'D15'}
    ]

    assert mean_reciprocal_rank(retrieved_results, relevant_results) == 0.0



def test_mean_reciprocal_rank_at_one_query():
    retrieved_results = [
        ['D1', 'D2', 'D3']
    ]

    relevant_results = [
        {'D2'},
    ]

    assert mean_reciprocal_rank(retrieved_results, relevant_results) == pytest.approx(0.5)

    