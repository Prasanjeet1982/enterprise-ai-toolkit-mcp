# System Architecture & Design

## Overview

Enterprise AI Toolkit MCP is a production-grade Model Context Protocol (MCP) server providing standardized, reusable AI capabilities to AI agents (Claude, Gemini, OpenAI, custom agents).

```mermaid
flowchart TD
    Agent[AI Agent / LLM Client] -->|MCP JSON-RPC / stdio or HTTP| Server[FastMCP Server]
    
    subgraph Core Framework
        Server --> Registry[Tool Registry]
        Server --> ResMgr[Resource Manager]
        Server --> PromptMgr[Prompt Manager]
        Server --> SecGuard[Prompt & SQL Security Guards]
    end
    
    subgraph Enterprise AI Tools
        Registry --> DocTools[Document Intelligence]
        Registry --> KGTools[Knowledge & RAG]
        Registry --> SQLTools[SQL Intelligence]
        Registry --> LLMTools[LLM Eval & Cost]
        Registry --> ArchTools[AI Architecture]
    end
    
    subgraph Abstraction & Infrastructure
        KGTools --> VectorStore[Local Vector Store]
        KGTools --> GraphEngine[InMemory / Neo4j KG]
        SQLTools --> SQLDB[SQLite / PostgreSQL Engine]
        DocTools --> LLMProv[Gemini / OpenAI / Mock LLM]
    end
```

## Core Architectural Layers

1. **MCP Transport & Protocol**: Implements JSON-RPC 2.0 protocol over stdio and HTTP streaming endpoints according to MCP specification (protocol version `2024-11-05`).
2. **Tool Registry & Lifecycle**: Dynamic registry supporting runtime registration, category grouping, schema auto-generation, enable/disable toggling, and structured metrics collection.
3. **Security & Governance Layer**:
   - `PromptGuard`: Regex & threat model analyzer detecting prompt injections and privilege escalation attempts.
   - `SQLGuard`: Enforces read-only database operations, blocks multi-statement queries, detects SQL injections, and flags unrestricted queries.
   - `InputValidator`: Guards against path traversal (`..` attacks) and file size exfiltration limits.
4. **LLM Abstraction Layer**: Pluggable provider interface (`LLMProvider`) supporting Google Gemini (`gemini-2.5-flash`), OpenAI (`gpt-4o-mini`), and `MockLLMProvider` for zero-dependency offline demo mode.
5. **Observability & Metrics**:
   - Structured JSON logging with trace context propagation (`request_id`).
   - Latency tracking, invocation counting, error rate metrics, and USD cost estimation per tool call.
