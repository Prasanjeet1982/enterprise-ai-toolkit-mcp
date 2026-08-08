"""
Text Chunker with sentence boundary preservation and overlapping sliding window.
"""

import uuid
from typing import List
from .loader import Document, DocumentChunk


class TextChunker:
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk_document(self, doc: Document) -> List[DocumentChunk]:
        chunks: List[DocumentChunk] = []
        text = doc.full_text

        if not text.strip():
            return chunks

        start = 0
        text_length = len(text)

        while start < text_length:
            end = min(start + self.chunk_size, text_length)

            # Try to snap to end of sentence or paragraph if possible
            if end < text_length:
                last_period = text.rfind(". ", start, end)
                if last_period != -1 and last_period > start + (self.chunk_size // 2):
                    end = last_period + 1

            chunk_text = text[start:end].strip()
            if chunk_text:
                chunk_id = f"chk-{uuid.uuid4().hex[:8]}"
                chunk = DocumentChunk(
                    chunk_id=chunk_id,
                    doc_id=doc.doc_id,
                    text=chunk_text,
                    page_number=1,
                    start_char=start,
                    end_char=end,
                    metadata={
                        "filename": doc.metadata.filename,
                        "file_type": doc.metadata.file_type,
                    },
                )
                chunks.append(chunk)

            start = end - self.chunk_overlap if end < text_length else text_length

        doc.chunks = chunks
        return chunks
