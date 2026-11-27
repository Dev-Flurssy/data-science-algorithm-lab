# 📄 Smart Document Search Engine

A Data Structures & Algorithms (DSA) project that implements the core concepts behind modern search engines from scratch. The project allows users to search through a collection of text documents and retrieve relevant results using techniques such as linear search, hash maps, inverted indexes, binary search, and document ranking.

---

## 🚀 Project Overview

Imagine having hundreds of documents on your computer:

- University lecture notes
- Programming textbooks
- Research papers
- Personal notes
- Project documentation
- Articles

You remember reading something about:

```text
binary search trees
```

but you cannot remember which document contains it.

Instead of manually opening every file, the Smart Document Search Engine searches the document collection and returns the most relevant documents, helping users quickly find the information they need.

The primary goal of this project is not only to build a working search engine but also to understand and implement the underlying algorithms and data structures that power real-world information retrieval systems.

---

##  Project Objectives

By completing this project, you will learn:

- Document processing and text normalization
- Searching large collections of documents
- Hash maps and efficient lookups
- Inverted index construction
- Binary search applications
- Document ranking techniques
- Search performance analysis
- Time and space complexity evaluation

---

## Features

### Essential Features

- Load and read TXT documents
- Text preprocessing and normalization
- Tokenization
- Keyword-based search
- Multi-document search
- Inverted index implementation
- Performance benchmarking

### Intermediate Features

- Phrase search
- Binary search on sorted vocabularies
- Document relevance ranking

### Advanced Features

- Search suggestions and autocomplete
- Enhanced ranking algorithms
- Extended document support

---

## Algorithms & Data Structures

### 1. Linear Search

The first search implementation scans each document individually to find matching keywords.

**Complexity:**

```text
O(N × L)
```

Where:

- N = Number of documents
- L = Average document length

---

### 2. Hash Maps

Documents and metadata are stored using dictionary-based key-value structures.

Example:

```python
documents = {
    "doc1": "Introduction to Python",
    "doc2": "Understanding Algorithms"
}
```

**Average Lookup Complexity:**

```text
O(1)
```

---

### 3. Inverted Index

The core retrieval structure of the project.

Instead of searching every document for every query, an index maps words to the documents that contain them.

Example:

```python
inverted_index = {
    "python": ["doc1", "doc3"],
    "algorithms": ["doc2", "doc3"],
    "binary": ["doc4"]
}
```

This dramatically improves search efficiency and mirrors the approach used by many modern search engines.

---

### 4. Binary Search

Binary search is used on sorted collections of indexed terms to locate words efficiently.

**Complexity:**

```text
O(log V)
```

Where:

- V = Vocabulary size

---

### 5. Sorting & Ranking

Matching documents are ranked based on relevance.

Future versions may incorporate:

- Term Frequency (TF)
- TF-IDF
- Custom relevance scoring

---

## Technology Stack

### Programming Language

- Python 3

### Core Libraries

- os
- pathlib
- re
- collections
- time
- pytest

### Optional Extensions

- NLTK
- Pandas
- NumPy
- Matplotlib

---

## Project Structure

```text
smart-document-search-engine/
│
├── data/
│   └── documents/
│
├── src/
│   ├── document_loader.py
│   ├── text_processor.py
│   ├── linear_search.py
│   ├── inverted_index.py
│   ├── search_engine.py
│   └── ranking.py
│
├── tests/
│   ├── test_document_loader.py
│   ├── test_text_processor.py
│   └── test_search_engine.py
│
├── benchmarks/
│
├── docs/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

##  Development Roadmap

### Milestone 1 — Research & Project Setup

- Understand how search engines work
- Create GitHub repository
- Prepare document dataset
- Design project architecture

---

### Milestone 2 — Document Processing

- Read TXT files
- Extract text
- Convert text to lowercase
- Remove punctuation
- Tokenize words

---

### Milestone 3 — Basic Search

- Implement linear search
- Search across multiple documents
- Return matching results
- Handle invalid and empty queries

---

### Milestone 4 — Inverted Index

- Build the index using dictionaries
- Map terms to document IDs
- Implement indexed search
- Compare against linear search

---

### Milestone 5 — Search Improvements

- Binary search on sorted vocabulary
- Phrase matching
- Document ranking

---

### Milestone 6 — Testing & Benchmarking

- Evaluate different dataset sizes
- Measure execution times
- Compare search methods
- Analyze time and space complexity

---

### Milestone 7 — Documentation & Presentation

- Complete documentation
- Add architecture diagrams
- Include screenshots
- Present benchmark results
- Write a technical article about the project

---

## How the Search Process Works

```text
User Query
     │
     ▼
Text Preprocessing
     │
     ▼
Search Engine
     │
 ┌───┴────────────┐
 │                │
 ▼                ▼
Linear Search   Inverted Index
 │                │
 └───────┬────────┘
         ▼
 Document Ranking
         ▼
 Search Results
```

---

## Example

### User Query

```text
binary search trees
```

### Expected Output

```text
1. data_structures_notes.txt
   Relevance Score: 0.92

2. algorithms_book.txt
   Relevance Score: 0.87

3. bst_tutorial.txt
   Relevance Score: 0.81
```

---

## Benchmark Goals

The project compares:

| Search Method | Average Search Complexity |
|--------------|---------------------------|
| Linear Search | O(N × L) |
| Indexed Search | Significantly Reduced Lookup Time |
| Binary Search | O(log V) |

Performance metrics to measure:

- Query execution time
- Index construction time
- Memory usage
- Search scalability

---

## Testing

Run all tests:

```bash
pytest
```

Run a specific test:

```bash
pytest tests/test_search_engine.py
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/smart-document-search-engine.git
```

Navigate to the project:

```bash
cd smart-document-search-engine
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

---

## Learning Outcomes

This project demonstrates practical implementation of:

- Data Structures
- Algorithms
- Hash Tables
- Binary Search
- Information Retrieval
- Text Processing
- Performance Optimization
- Software Testing

It is designed as both a functional application and a portfolio project showcasing core computer science principles.

---

## Future Improvements

- TF-IDF ranking
- Boolean query support (AND, OR, NOT)
- Autocomplete suggestions
- PDF and DOCX support
- Semantic search using NLP
- Web interface 
- Search analytics dashboard

---

## Author

**Bisola Sodikat Alayande**

Junior Developer | AI Engineering Student

---

## License

This project is licensed under the MIT License.