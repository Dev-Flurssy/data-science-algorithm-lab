from algorithms.bfs import bfs
from data.campus_graph import graph
import pytest


def test_bfs():
    result = bfs(graph, 'University Main Gate', 'Administration Building')
    assert result == ['University Main Gate', 'Law Faculty', 'Administration Building']

    