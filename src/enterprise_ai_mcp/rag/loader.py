"""
Document Loader and Normalized Document Data Models.
"""

import os
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional


@dataclass
class DocumentChunk:
    chunk_id: str
    doc_id: str
    text: str
    page_number: int
    start_char: int
    end_char: int
    metadata: Dict[str, Any] = field(default_factory=dict)
    embedding: Optional[List[float]] = None


@dataclass
class DocumentPage:
    page_number: int
    text: str
    headings: List[str] = field(default_factory=list)


@dataclass
class DocumentMetadata:
    filename: str
    file_type: str
    size_bytes: int
    page_count: int
    char_count: int
    author: Optional[str] = None
    created_at: Optional[str] = None


@dataclass
class Document:
    doc_id: str
    metadata: DocumentMetadata
    pages: List[DocumentPage]
    full_text: str
    chunks: List[DocumentChunk] = field(default_factory=list)


class DocumentLoader:
    @staticmethod
    def load_from_text(text: str, filename: str = "document.txt", doc_id: Optional[str] = None) -> Document:
        import uuid
        d_id = doc_id or f"doc-{uuid.uuid4().hex[:8]}"
        pages = [DocumentPage(page_number=1, text=text, headings=[])]

        metadata = DocumentMetadata(
            filename=filename,
            file_type="txt",
            size_bytes=len(text.encode("utf-8")),
            page_count=1,
            char_count=len(text),
        )

        return Document(
            doc_id=d_id,
            metadata=metadata,
            pages=pages,
            full_text=text,
        )

    @staticmethod
    def load_file(file_path: str, doc_id: Optional[str] = None) -> Document:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Document file not found: {file_path}")

        filename = os.path.basename(file_path)
        ext = filename.split(".")[-1].lower()

        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        return DocumentLoader.load_from_text(content, filename=filename, doc_id=doc_id)
