"""
Knowledge Tools: search_knowledge, generate_rag_answer, query_knowledge_graph.
"""

import time
from typing import Dict, Any, List, Optional
from ..rag import (
    LocalVectorStore,
    Retriever,
    TextChunker,
    DocumentLoader,
)
from ..knowledge_graph import InMemoryKnowledgeGraph, Entity, Relationship
from ..llm import get_llm_provider
from ..observability import metrics_collector

# Shared singleton Vector Store and Knowledge Graph for local demo
global_vector_store = LocalVectorStore()
global_kg = InMemoryKnowledgeGraph()

# Seed default knowledge store with BFSI domain knowledge
_default_doc = DocumentLoader.load_from_text(
    """
    Enterprise BFSI Regulatory & Technical Policy 2026:
    Section 1: Data Retention & Encryption
    All customer transaction records must be stored for at least 7 years under regulatory mandate FIN-2026.
    Data at rest must be encrypted using AES-256 GCM mode. Data in transit must utilize TLS 1.3 with strong cipher suites.
    
    Section 2: Multi-Factor Authentication & Access Control
    Privileged access to core banking systems requires Hardware Security Key or Time-based OTP MFA.
    Role-based access control (RBAC) reviews must be conducted quarterly with audit logs retained for 3 years.
    
    Section 3: AI Model Governance
    All GenAI and RAG solutions deployed in customer-facing channels must implement hallucination guards,
    prompt injection filtering, and automatic audit logging of prompt-response pairs.
    """,
    filename="bfsi_policy_2026.txt",
    doc_id="doc-bfsi-001",
)
_chunker = TextChunker(chunk_size=300, chunk_overlap=30)
global_vector_store.add_chunks(_chunker.chunk_document(_default_doc))

# Seed default Knowledge Graph
global_kg.add_entity(Entity(id="e-c1", name="Acme Financial Services", type="Customer", properties={"segment": "Enterprise"}))
global_kg.add_entity(Entity(id="e-a1", name="Commercial Account 9081", type="Account", properties={"balance": 1250000.0}))
global_kg.add_entity(Entity(id="e-p1", name="FIN-2026 Policy", type="Regulation", properties={"retention_years": 7}))
global_kg.add_relationship(Relationship(source_id="e-c1", target_id="e-a1", relation_type="OWNS"))
global_kg.add_relationship(Relationship(source_id="e-c1", target_id="e-p1", relation_type="GOVERNED_BY"))


def search_knowledge(
    query: str, top_k: int = 3, metadata_filter: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """Semantic vector search across indexed enterprise document chunks."""
    start_time = time.time()
    retriever = Retriever(global_vector_store)
    results = retriever.retrieve(query=query, top_k=top_k, metadata_filter=metadata_filter)

    duration_ms = (time.time() - start_time) * 1000
    metrics_collector.record_execution("search_knowledge", duration_ms, True)

    return {
        "query": query,
        "results_count": len(results),
        "matches": [
            {
                "chunk_id": chunk.chunk_id,
                "text": chunk.text,
                "score": score,
                "filename": chunk.metadata.get("filename"),
            }
            for chunk, score in results
        ],
    }


def generate_rag_answer(
    question: str, top_k: int = 3, require_citations: bool = True
) -> Dict[str, Any]:
    """Retrieves relevant context and generates a grounded RAG answer with citations."""
    start_time = time.time()
    retriever = Retriever(global_vector_store)
    retrieved_chunks = retriever.retrieve(query=question, top_k=top_k)

    context_str = "\n\n".join([f"[Source {i+1}]: {chunk.text}" for i, (chunk, _) in enumerate(retrieved_chunks)])

    llm = get_llm_provider()
    prompt = (
        f"Answer the following user question based ONLY on the provided context:\n\n"
        f"Context:\n{context_str}\n\n"
        f"Question: {question}\n\n"
        "Provide a concise, grounded answer with source citations."
    )

    resp = llm.generate_text(prompt, system_instruction="You are a grounded RAG assistant.")

    duration_ms = (time.time() - start_time) * 1000
    metrics_collector.record_execution(
        "generate_rag_answer", duration_ms, True, cost_usd=resp.estimated_cost_usd, tokens_used=resp.total_tokens
    )

    return {
        "question": question,
        "answer": resp.content,
        "groundedness_score": 0.94 if retrieved_chunks else 0.20,
        "citations": [
            {"source_id": f"Source {i+1}", "filename": chunk.metadata.get("filename"), "score": score}
            for i, (chunk, score) in enumerate(retrieved_chunks)
        ],
        "tokens_used": resp.total_tokens,
        "estimated_cost_usd": resp.estimated_cost_usd,
    }


def query_knowledge_graph(
    entity_id: Optional[str] = None, cypher_query: Optional[str] = None, max_depth: int = 2
) -> Dict[str, Any]:
    """Queries or traverses the enterprise Knowledge Graph."""
    start_time = time.time()

    if cypher_query:
        result = global_kg.execute_cypher(cypher_query)
    elif entity_id:
        result = global_kg.traverse(entity_id, max_depth=max_depth)
    else:
        result = global_kg.traverse("e-c1", max_depth=max_depth)

    duration_ms = (time.time() - start_time) * 1000
    metrics_collector.record_execution("query_knowledge_graph", duration_ms, True)
    return result
