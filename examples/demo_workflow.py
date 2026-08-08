"""
Standalone Python script demonstrating E2E MCP Orchestration for BFSI document processing.
"""

from enterprise_ai_mcp.mcp.registry import tool_registry
from enterprise_ai_mcp.tools import (
    extract_document,
    summarize_document,
    generate_rag_answer,
    query_knowledge_graph,
    generate_sql,
    execute_sql,
    design_ai_architecture,
)


def main():
    print("=== Enterprise AI Toolkit MCP - E2E Orchestration Demo ===")

    # 1. Document Extraction
    with open("examples/data/regulatory_compliance.txt", "r") as f:
        doc_text = f.read()

    print("\n1. Executing extract_document...")
    extracted = extract_document(doc_text, filename="regulatory_compliance.txt")
    print(f"Extracted {extracted['char_count']} chars, {extracted['total_chunks']} chunks.")

    # 2. RAG Query
    print("\n2. Executing generate_rag_answer...")
    answer = generate_rag_answer("What is the data retention requirement for customer records?")
    print(f"RAG Answer: {answer['answer']}\nGroundedness Score: {answer['groundedness_score']}")

    # 3. Knowledge Graph Traversal
    print("\n3. Executing query_knowledge_graph...")
    kg = query_knowledge_graph(entity_id="e-c1")
    print(f"Graph nodes: {[n['name'] for n in kg['nodes']]}")

    # 4. SQL Intelligence
    print("\n4. Executing generate_sql and execute_sql...")
    sql_gen = generate_sql("Show total transaction amount by account")
    sql_res = execute_sql(sql_gen["sql"])
    print(f"SQL Output ({sql_res['row_count']} rows): {sql_res['data']}")

    # 5. Architecture Design
    print("\n5. Executing design_ai_architecture...")
    arch = design_ai_architecture("Automate credit agreement reviews")
    print(f"Recommended Stack: {arch['recommended_components']['primary_llm']} + {arch['recommended_components']['vector_database']}")


if __name__ == "__main__":
    main()
