from src.rag.document_loader import load_cobol_documents

directory = "sample-data/COBOL"

documents = load_cobol_documents(directory)

assert isinstance(documents, list)
assert len(documents) == 2

for document in documents:
    assert "file" in document
    assert "program_id" in document
    assert "paragraphs" in document

print("Document loader tests passed!")