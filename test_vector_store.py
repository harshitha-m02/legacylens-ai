
from src.rag.document_loader import load_cobol_documents
from src.rag.chunking import chunk_cobol_documents
from src.rag.embedding_generator import generate_embeddings
from src.rag.vector_store import VectorStore

directory = "sample-data/COBOL"

# Prepare embedded documents
parsed_documents = load_cobol_documents(directory)
chunks = chunk_cobol_documents(parsed_documents)
embedded_chunks = generate_embeddings(chunks)

# Create vector store
vector_store = VectorStore(dimension=768)

vector_store.add_documents(embedded_chunks)

# Validate indexing
assert vector_store.count() == len(embedded_chunks)

print("Vector indexing tests passed!")
print("Indexed documents:", vector_store.count())

# Test retrieval using an existing document embedding
query_embedding = embedded_chunks[1]["embedding"]

results = vector_store.search(query_embedding, top_k=2)

assert len(results) > 0
assert results[0]["section"] == "PROCESS-WITHDRAWAL"

print("\nRetrieved documents:")

for result in results:
    print(
        result["section"],
        "Similarity:",
        round(result["similarity_score"], 4)
    )

print("\nVector search tests passed!")
