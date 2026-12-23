from src.rag.document_loader import load_cobol_documents
from src.rag.chunking import chunk_cobol_documents

directory = "sample-data/COBOL"

parsed_documents = load_cobol_documents(directory)
chunks = chunk_cobol_documents(parsed_documents)

assert isinstance(chunks, list)

for chunk in chunks:
    assert chunk["file_name"]
    assert chunk["program_id"]
    assert chunk["language"] == "COBOL"
    assert chunk["section"]
    assert chunk["start_line"] > 0
    assert chunk["end_line"] >= chunk["start_line"]
    assert chunk["content"]

print("Chunking tests passed!")

print("\nGenerated chunks:")

for chunk in chunks:
    print(
        f'{chunk["file_name"]} | '
        f'{chunk["section"]} | '
        f'Lines {chunk["start_line"]}-{chunk["end_line"]}'
    )