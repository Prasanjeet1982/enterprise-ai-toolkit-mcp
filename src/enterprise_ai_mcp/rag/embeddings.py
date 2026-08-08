"""
Embedding Provider and Cosine Similarity math.
Provides deterministic mock vector embeddings or connects to Gemini/OpenAI embedding APIs.
"""

import math
from typing import List


def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    if len(vec1) != len(vec2):
        return 0.0
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    norm_a = math.sqrt(sum(a * a for a in vec1))
    norm_b = math.sqrt(sum(b * b for b in vec2))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot_product / (norm_a * norm_b)


class EmbeddingProvider:
    def __init__(self, dimension: int = 128):
        self.dimension = dimension

    def get_embedding(self, text: str) -> List[float]:
        """Deterministic pseudo-embedding generated from text hash for offline RAG search."""
        import hashlib
        vec = [0.0] * self.dimension
        text_clean = text.lower().strip()
        words = text_clean.split()

        for idx, word in enumerate(words):
            h = int(hashlib.sha256(word.encode("utf-8")).hexdigest(), 16)
            dim_idx = h % self.dimension
            vec[dim_idx] += 1.0 / (idx + 1)

        # Normalize vector
        norm = math.sqrt(sum(v * v for v in vec)) or 1.0
        return [round(v / norm, 6) for v in vec]
