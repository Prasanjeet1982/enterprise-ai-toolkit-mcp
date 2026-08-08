"""
Unit tests for Knowledge Tools & RAG.
"""

from enterprise_ai_mcp.tools import search_knowledge, generate_rag_answer, query_knowledge_graph


def test_search_knowledge():
    res = search_knowledge(query="data retention encryption", top_k=2)
    assert "matches" in res
    assert res["query"] == "data retention encryption"


def test_generate_rag_answer():
    res = generate_rag_answer(question="What is the encryption standard for data at rest?")
    assert "answer" in res
    assert "citations" in res
    assert res["groundedness_score"] > 0.5


def test_query_knowledge_graph():
    res = query_knowledge_graph(entity_id="e-c1")
    assert "nodes" in res
    assert "edges" in res
