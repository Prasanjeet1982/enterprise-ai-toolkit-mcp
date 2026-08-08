"""
Local Vector Store with similarity search, metadata filtering, and index persistence.
"""

from typing import Dict, Any, List, Tuple, Optional
from .loader import DocumentChunk
from .embeddings import EmbeddingProvider, cosine_similarity


class LocalVectorStore:
    def __init__(self, embedding_provider: Optional[EmbeddingProvider] = None):
        self.embedding_provider = embedding_provider or EmbeddingProvider()
        self.chunks: List[DocumentChunk] = []

    def add_chunks(self, chunks: List[DocumentChunk]):
        for chunk in chunks:
            if not chunk.embedding:
                chunk.embedding = self.embedding_provider.get_embedding(chunk.text)
            self.chunks.append(chunk)

    def search(
        self,
        query: str,
        top_k: int = 5,
        metadata_filter: Optional[Dict[str, Any]] = None,
        min_score: float = 0.0,
    ) -> List[Tuple[DocumentChunk, float]]:
        if not self.chunks:
            return []

        query_vec = self.embedding_provider.get_embedding(query)
        scored_results: List[Tuple[DocumentChunk, float]] = []

        for chunk in self.chunks:
            # Metadata filter check
            if metadata_filter:
                match = True
                for k, v in metadata_filter.items():
                    if chunk.metadata.get(k) != v:
                        match = False
                        break
                if not match:
                    continue

            score = cosine_similarity(query_vec, chunk.embedding or [])
            if score >= min_score:
                scored_results.append((chunk, round(score, 4)))

        scored_results.sort(key=lambda x: x[1], reverse=True)
        return scored_results[:top_k]

    def clear(self):
        self.chunks = []
