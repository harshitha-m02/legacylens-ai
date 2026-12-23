
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

EMBEDDING_MODEL = "gemini-embedding-2"
EMBEDDING_DIMENSIONS = 768


def generate_embeddings(chunks):
    """Generate embeddings for COBOL RAG chunks."""

    if not chunks:
        return []

    # Prepare text for embedding
    contents = []


    for chunk in chunks:
        text = (
            f"Program: {chunk['program_id']}\n"
            f"Language: {chunk['language']}\n"
            f"Paragraph: {chunk['section']}\n"
            f"Source Code:\n{chunk['content']}"
        )

        content = types.Content(
            parts=[
                types.Part.from_text(text=text)
            ]
        )

        contents.append(content)

    # Generate embeddings in one API request
    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=contents,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT",
            output_dimensionality=EMBEDDING_DIMENSIONS
        )
    )

    if len(response.embeddings) != len(chunks):
        raise ValueError("Embedding count does not match chunk count")

    # Attach embeddings to their original chunks
    embedded_chunks = []

    for chunk, embedding in zip(chunks, response.embeddings):
        embedded_chunk = chunk.copy()
        embedded_chunk["embedding"] = embedding.values

        embedded_chunks.append(embedded_chunk)

    return embedded_chunks
