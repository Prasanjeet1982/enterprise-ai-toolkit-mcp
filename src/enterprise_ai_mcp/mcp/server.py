"""
FastMCP Server implementation supporting stdio and HTTP transports.
Wires tool registry, 16 MCP tools, resources, and prompts into a unified server.
"""

import json
import sys
import time
from typing import Dict, Any, List, Optional
from .registry import tool_registry
from .resources import mcp_resource_manager
from .prompts import mcp_prompt_manager
from ..tools import (
    extract_document,
    summarize_document,
    analyze_contract,
    search_knowledge,
    generate_rag_answer,
    query_knowledge_graph,
    generate_sql,
    validate_sql,
    execute_sql,
    analyze_database_schema,
    evaluate_llm,
    estimate_llm_cost,
    analyze_prompt,
    recommend_llm,
    design_ai_architecture,
    estimate_ai_solution_cost,
)
from ..observability import logger, metrics_collector, set_request_id, get_request_id
from ..security import authenticate_api_key, SecurityViolationError


def register_all_tools():
    """Registers all 16 enterprise tools with the registry."""
    # Document Tools
    tool_registry.register(
        "extract_document", extract_document, "documents",
        "Extracts text, pages, metadata, and headings from documents.", "LOW", False, False
    )
    tool_registry.register(
        "summarize_document", summarize_document, "documents",
        "Generates executive summary, key takeaways, and action items.", "LOW", True, False
    )
    tool_registry.register(
        "analyze_contract", analyze_contract, "documents",
        "Analyzes legal contracts for parties, key dates, risks, and risk score.", "MEDIUM", True, False
    )

    # Knowledge Tools
    tool_registry.register(
        "search_knowledge", search_knowledge, "knowledge",
        "Semantic vector search over indexed enterprise document chunks.", "LOW", False, False
    )
    tool_registry.register(
        "generate_rag_answer", generate_rag_answer, "knowledge",
        "Retrieves context and generates grounded RAG answer with citations.", "LOW", True, False
    )
    tool_registry.register(
        "query_knowledge_graph", query_knowledge_graph, "knowledge",
        "Queries and traverses entity-relationship Knowledge Graph.", "LOW", False, False
    )

    # Data Tools
    tool_registry.register(
        "generate_sql", generate_sql, "data",
        "Generates SQL query from natural language question with explanation and risk level.", "MEDIUM", True, False
    )
    tool_registry.register(
        "validate_sql", validate_sql, "data",
        "Validates SQL query against security policies and dangerous keywords.", "LOW", False, False
    )
    tool_registry.register(
        "execute_sql", execute_sql, "data",
        "Safely executes read-only SQL queries against the enterprise database.", "MEDIUM", False, True
    )
    tool_registry.register(
        "analyze_database_schema", analyze_database_schema, "data",
        "Inspects database schema, foreign keys, row counts, and optimization tips.", "LOW", False, True
    )

    # LLM Tools
    tool_registry.register(
        "evaluate_llm", evaluate_llm, "llm",
        "Evaluates LLM output across correctness, relevance, faithfulness, and groundedness.", "LOW", False, False
    )
    tool_registry.register(
        "estimate_llm_cost", estimate_llm_cost, "llm",
        "Calculates daily, monthly, and annual LLM costs based on model pricing.", "LOW", False, False
    )
    tool_registry.register(
        "analyze_prompt", analyze_prompt, "llm",
        "Analyzes prompt for security risks, prompt injection, and efficiency.", "LOW", False, False
    )
    tool_registry.register(
        "recommend_llm", recommend_llm, "llm",
        "Recommends optimal LLM model based on budget, latency, and use case.", "LOW", False, False
    )

    # Architecture Tools
    tool_registry.register(
        "design_ai_architecture", design_ai_architecture, "architecture",
        "Generates complete enterprise AI architecture design with tech stack and Mermaid diagram.", "LOW", False, False
    )
    tool_registry.register(
        "estimate_ai_solution_cost", estimate_ai_solution_cost, "architecture",
        "Calculates Total Cost of Ownership (TCO) for enterprise GenAI solution.", "LOW", False, False
    )


# Ensure tools are registered at import time
register_all_tools()


class MCPServer:
    """Core MCP Server processing JSON-RPC 2.0 requests."""

    def process_rpc_request(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        req_id = request_data.get("id")
        method = request_data.get("method")
        params = request_data.get("params", {})
        set_request_id(f"mcp-{req_id or 'anon'}")

        if method == "initialize":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {
                        "tools": {},
                        "resources": {},
                        "prompts": {},
                    },
                    "serverInfo": {
                        "name": "Enterprise AI Toolkit MCP",
                        "version": "0.1.0",
                    },
                },
            }

        elif method == "tools/list":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"tools": tool_registry.list_tools()},
            }

        elif method == "tools/call":
            tool_name = params.get("name")
            arguments = params.get("arguments", {})

            try:
                result = tool_registry.execute_tool(tool_name, arguments)
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [
                            {
                                "type": "text",
                                "text": json.dumps(result, indent=2),
                            }
                        ],
                        "isError": False,
                    },
                }
            except Exception as e:
                logger.error(f"Error executing tool '{tool_name}': {e}")
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [{"type": "text", "text": f"Tool Execution Error: {str(e)}"}],
                        "isError": True,
                    },
                }

        elif method == "resources/list":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "resources": [
                        {"uri": "resource://enterprise-ai/catalog", "name": "Capabilities Catalog"},
                        {"uri": "resource://enterprise-ai/configuration", "name": "Server Configuration"},
                        {"uri": "resource://enterprise-ai/model-registry", "name": "Model Registry"},
                        {"uri": "resource://enterprise-ai/tool-metrics", "name": "Tool Metrics"},
                    ]
                },
            }

        elif method == "resources/read":
            uri = params.get("uri", "")
            res_data = mcp_resource_manager.get_resource(uri)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "contents": [
                        {
                            "uri": uri,
                            "mimeType": "application/json",
                            "text": json.dumps(res_data, indent=2),
                        }
                    ]
                },
            }

        elif method == "prompts/list":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"prompts": mcp_prompt_manager.list_prompts()},
            }

        elif method == "prompts/get":
            prompt_name = params.get("name")
            arguments = params.get("arguments", {})
            prompt_res = mcp_prompt_manager.get_prompt(prompt_name, arguments)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": prompt_res,
            }

        else:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {
                    "code": -32601,
                    "message": f"Method '{method}' not found.",
                },
            }

    def run_stdio(self):
        """Runs the MCP server in stdio transport mode for MCP clients like Claude Desktop."""
        logger.info("Starting Enterprise AI Toolkit MCP Server in stdio transport mode...")
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            try:
                request = json.loads(line)
                response = self.process_rpc_request(request)
                sys.stdout.write(json.dumps(response) + "\n")
                sys.stdout.flush()
            except json.JSONDecodeError:
                err_resp = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {"code": -32700, "message": "Parse error: Invalid JSON"},
                }
                sys.stdout.write(json.dumps(err_resp) + "\n")
                sys.stdout.flush()


mcp_server = MCPServer()
