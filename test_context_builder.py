
from src.rag.document_loader import load_cobol_documents
from src.rag.chunking import chunk_cobol_documents
from src.rag.embedding_generator import generate_embeddings
from src.rag.vector_store import VectorStore
from src.rag.retriever import retrieve_context
from src.rag.context_builder import build_hybrid_context

directory = "sample-data/COBOL"

# Load and parse
parsed_documents = load_cobol_documents(directory)

# Create chunks
chunks = chunk_cobol_documents(parsed_documents)

# Generate embeddings
embedded_chunks = generate_embeddings(chunks)

# Build vector store
vector_store = VectorStore(dimension=768)
vector_store.add_documents(embedded_chunks)

# Retrieve relevant paragraphs
query = "What happens when the withdrawal amount exceeds the account balance?"

retrieved_chunks = retrieve_context(
    query,
    vector_store,
    top_k=2
)

# Build hybrid context
hybrid_context = build_hybrid_context(
    retrieved_chunks,
    parsed_documents
)

# Validate
assert len(hybrid_context) > 0

for context in hybrid_context:

    assert context["program_id"]
    assert context["paragraph"]

    if context["paragraph"] == "PROCESS-WITHDRAWAL":
        assert len(context["arithmetic"]) > 0
        assert len(context["move_operations"]) > 0
        assert len(context["conditions"]) > 0

    if context["paragraph"] == "VALIDATE-ACCOUNT":
        assert len(context["display_operations"]) > 0

print("\nHybrid context tests passed!")
