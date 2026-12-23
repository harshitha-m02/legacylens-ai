
import numpy as np


class VectorStore:

    def __init__(self, dimension=768):
        self.dimension = dimension
        self.vectors = np.empty(
            (0, dimension),
            dtype=np.float32
        )
        self.documents = []

    def add_documents(self, embedded_chunks):
        """Add embedded COBOL chunks to the vector store."""

        if not embedded_chunks:
            return

        vectors = np.array(
            [chunk["embedding"] for chunk in embedded_chunks],
            dtype=np.float32
        )

        if vectors.ndim != 2 or vectors.shape[1] != self.dimension:
            raise ValueError("Invalid embedding dimensions")

        # Normalize vectors
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)

        if np.any(norms == 0):
            raise ValueError("Zero-length embedding encountered")

        vectors = vectors / norms

        self.vectors = np.vstack((self.vectors, vectors))

        for chunk in embedded_chunks:
            document = chunk.copy()
            document.pop("embedding", None)
            self.documents.append(document)

    def search(self, query_embedding, top_k=3):
        """Retrieve the most similar COBOL chunks."""

        if len(self.documents) == 0:
            return []

        query_vector = np.array(
            query_embedding,
            dtype=np.float32
        ).reshape(1, -1)

        if query_vector.shape[1] != self.dimension:
            raise ValueError("Invalid query embedding dimensions")

        norm = np.linalg.norm(query_vector)

        if norm == 0:
            raise ValueError("Query embedding cannot be zero")

        query_vector = query_vector / norm

        similarities = np.dot(self.vectors, query_vector.T).flatten()

        top_indices = np.argsort(similarities)[::-1][:top_k]

        results = []

        for index in top_indices:
            result = self.documents[index].copy()
            result["similarity_score"] = float(similarities[index])
            results.append(result)

        return results

    def count(self):
        return len(self.documents)
