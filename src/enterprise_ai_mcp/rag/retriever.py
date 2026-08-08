"""
RAG Retriever and Reranker components.
"""

from typing import List, Tuple, Dict, Any, Optional
from .loader import DocumentChunk
from .vector_store import LocalVectorStore


class Reranker:
    """Reranks retrieved context chunks using keyword overlap and score boosting."""

    def rerank(
        self, query: str, scored_chunks: List[Tuple[DocumentChunk, float]]
    ) -> List[Tuple[DocumentChunk, float]]:
        query_terms = set(query.lower().split())
        reranked = []

        for chunk, score in scored_chunks:
            chunk_terms = set(chunk.text.lower().split())
            overlap = len(query_terms.intersection(chunk_terms)) / (len(query_terms) or 1)
            boosted_score = (score * 0.7) + (overlap * 0.3)
            reranked.append((chunk, round(boosted_score, 4)))

        reranked.sort(key=lambda x: x[1], reverse=True)
        return reranked


class Retriever:
    def __init__(self, vector_store: LocalVectorStore, reranker: Optional[Reranker] = None):
        self.vector_store = vector_store
        self.reranker = reranker or Reranker()

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        metadata_filter: Optional[Dict[str, Any]] = None,
    ) -> List[Tuple[DocumentChunk, float]]:
        initial_results = self.vector_store.search(
            query=query, top_k=top_k * 2, metadata_filter=metadata_filter
        )
        if not initial_results:
            return []
        reranked = self.reranker.rerank(query, initial_results)
        return reranked[:top_k]
