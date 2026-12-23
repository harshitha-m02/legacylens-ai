
from src.rag.document_loader import load_cobol_documents
from src.rag.chunking import chunk_cobol_documents
from src.rag.embedding_generator import generate_embeddings
from src.rag.vector_store import VectorStore
from src.rag.retriever import retrieve_context

# Build document collection
directory = "sample-data/COBOL"

parsed_documents = load_cobol_documents(directory)
chunks = chunk_cobol_documents(parsed_documents)
embedded_chunks = generate_embeddings(chunks)

# Build vector store
vector_store = VectorStore(dimension=768)
vector_store.add_documents(embedded_chunks)

# Natural-language query
query = "What happens when the withdrawal amount exceeds the account balance?"

# Retrieve relevant context
results = retrieve_context(
    query,
    vector_store,
    top_k=2
)

print("\nUser Query:", query)
print("\nRetrieved Context:")

for result in results:
    print("\nProgram:", result["program_id"])
    print("Paragraph:", result["section"])
    print("Similarity:", round(result["similarity_score"], 4))
    print("Source:", result["content"])

assert len(results) > 0

print("\nRetrieval tests passed!")
