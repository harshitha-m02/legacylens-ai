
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


def embed_query(query):
    """Generate an embedding for a user's question."""

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=[
            types.Content(
                parts=[
                    types.Part.from_text(text=query)
                ]
            )
        ],
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY",
            output_dimensionality=EMBEDDING_DIMENSIONS
        )
    )

    return response.embeddings[0].values


def retrieve_context(query, vector_store, top_k=3):
    """Retrieve relevant COBOL source chunks."""

    query_embedding = embed_query(query)

    results = vector_store.search(
        query_embedding,
        top_k=top_k
    )

    return results
