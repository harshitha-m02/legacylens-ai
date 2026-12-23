from src.rag.document_loader import load_cobol_documents
from src.rag.chunking import chunk_cobol_documents
from src.rag.embedding_generator import generate_embeddings
from src.rag.vector_store import VectorStore
from src.rag.retriever import retrieve_context
from src.rag.context_builder import build_hybrid_context
from src.rag.answer_generator import generate_answer


# Step 1: Load and parse COBOL documents
directory = "sample-data/COBOL"

parsed_documents = load_cobol_documents(directory)


# Step 2: Generate paragraph-level chunks
chunks = chunk_cobol_documents(parsed_documents)


# Step 3: Generate embeddings
embedded_chunks = generate_embeddings(chunks)


# Step 4: Store embedded documents
vector_store = VectorStore(dimension=768)
vector_store.add_documents(embedded_chunks)


# Step 5: Retrieve relevant paragraphs
query = "What happens when the withdrawal amount exceeds the account balance?"

retrieved_chunks = retrieve_context(
    query,
    vector_store,
    top_k=2
)


# Step 6: Build hybrid context
hybrid_context = build_hybrid_context(
    retrieved_chunks,
    parsed_documents
)


# Step 7: Generate answer
answer = generate_answer(query, hybrid_context)


# Step 8: Validate and display result
assert answer is not None
assert len(answer.strip()) > 0

print("\nUser Query:")
print(query)

print("\nHybrid Context:")
for chunk in hybrid_context:
    print(f"Program: {chunk['program_id']}")
    print(f"Paragraph: {chunk['paragraph']}")
    print(f"Variables: {len(chunk.get('variables', []))}")
    print(f"Calls: {len(chunk.get('calls', []))}")

print("\nGenerated Answer:")
print(answer)

print("\nHybrid answer generation tests passed!")