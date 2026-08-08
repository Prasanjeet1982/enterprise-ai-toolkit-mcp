# MCP Tools Documentation

The Enterprise AI Toolkit MCP Server exposes 16 standardized enterprise AI tools across 5 categories.

## 1. Document Intelligence Tools

| Tool Name | Risk Level | Description |
|---|---|---|
| `extract_document` | LOW | Extracts normalized text, pages, metadata, headings, and character chunks from PDF, TXT, or DOCX documents. |
| `summarize_document` | LOW | Generates executive summary, key takeaways, sentiment, and action items from text at requested detail level. |
| `analyze_contract` | MEDIUM | Audits legal contracts to identify parties, key dates, financial terms, obligations, risks, and risk score. |

## 2. Knowledge Tools

| Tool Name | Risk Level | Description |
|---|---|---|
| `search_knowledge` | LOW | Performs semantic cosine similarity vector search over indexed enterprise document chunks with metadata filtering. |
| `generate_rag_answer` | LOW | Retrieves top context chunks, reranks relevance, and generates grounded RAG answers with citations. |
| `query_knowledge_graph` | LOW | Queries or traverses the entity-relationship Knowledge Graph (Nodes, Edges, Properties, Cypher validation). |

## 3. Data & SQL Tools

| Tool Name | Risk Level | Description |
|---|---|---|
| `generate_sql` | MEDIUM | Translates natural language business questions into valid SQL queries with schema context and risk assessment. |
| `validate_sql` | LOW | Validates SQL query syntax against dangerous operations (DROP, DELETE, TRUNCATE) and injection patterns. |
| `execute_sql` | MEDIUM | Safely executes read-only SQL queries against the enterprise database and returns structured table rows. |
| `analyze_database_schema` | LOW | Inspects table schemas, foreign key constraints, row counts, and indexing optimization recommendations. |

## 4. LLM & AI Tools

| Tool Name | Risk Level | Description |
|---|---|---|
| `evaluate_llm` | LOW | Evaluates LLM responses across correctness, relevance, faithfulness, groundedness, latency, and cost. |
| `estimate_llm_cost` | LOW | Calculates daily, monthly, and annual LLM costs across Gemini, OpenAI, and Claude model pricing tiers. |
| `analyze_prompt` | LOW | Analyzes prompts for prompt injection threats, jailbreak attempts, token efficiency, and clarity scores. |
| `recommend_llm` | LOW | Recommends optimal LLM model based on budget, latency requirements, privacy constraints, and context length. |

## 5. Architecture Tools

| Tool Name | Risk Level | Description |
|---|---|---|
| `design_ai_architecture` | LOW | Generates complete cloud AI architecture designs with recommended components, security, and Mermaid diagrams. |
| `estimate_ai_solution_cost` | LOW | Calculates total cost of ownership (TCO) for enterprise GenAI platforms (LLM, vector DB, compute, storage). |
