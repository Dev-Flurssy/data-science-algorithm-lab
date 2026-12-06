from inverted_index import build_inverted_index, build_positional_index
# python -m pytest tests/test_python_file/test_inverted_index.py -v


def test_build_inverted_index():
    documnets = {
        'doc1': 'machine learning is useful',
        'doc2': 'machine learning is powerful',
        'doc3': 'python programming is useful'
    }