from pathlib import Path

def load_document(directory):

    directory= Path(directory)

    if not directory.exists():
        raise FileNotFoundError(
            f'File directory not found: {directory}'
        )

    if not directory.is_dir():
        raise NotADirectoryError(
            f'Not a Directory: {directory}'
        )

    documents = {}
    files = sorted(directory.glob('*.txt'))

    for file in files:
        content = file.read_text(encoding='utf-8').strip()

        document_id = file.stem()
        documents[document_id] = content

    return documents
        