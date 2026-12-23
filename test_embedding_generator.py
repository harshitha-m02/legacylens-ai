
from src.rag.document_loader import load_cobol_documents
from src.rag.chunking import chunk_cobol_documents
from src.rag.embedding_generator import generate_embeddings

directory = "sample-data/COBOL"

parsed_documents = load_cobol_documents(directory)
chunks = chunk_cobol_documents(parsed_documents)

embedded_chunks = generate_embeddings(chunks)

assert len(embedded_chunks) == len(chunks)

for chunk in embedded_chunks:
    assert "embedding" in chunk
    assert len(chunk["embedding"]) == 768
    assert all(isinstance(value, float) for value in chunk["embedding"])

    print(
        chunk["program_id"],
        chunk["section"],
        "Vector dimensions:",
        len(chunk["embedding"])
    )

print("Embedding tests passed!")
