"""
Command Line Interface (CLI) for Enterprise AI Toolkit MCP.
Commands:
- server: Start the MCP Server
- list-tools: Display available tools
- inspect-tool: View schema and metadata for a tool
- health: Run system health check
- config: Display server configuration
- demo: Execute end-to-end BFSI demo workflow
"""

import argparse
import json
import sys
from .mcp.registry import tool_registry
from .mcp.server import mcp_server
from .mcp.resources import mcp_resource_manager
from .config import settings
from .observability import logger


def main():
    parser = argparse.ArgumentParser(
        prog="enterprise-ai-mcp",
        description="Enterprise AI Toolkit MCP CLI",
    )
    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    # server
    server_parser = subparsers.add_parser("server", help="Start the MCP Server")
    server_parser.add_argument("--transport", choices=["stdio", "http"], default="stdio", help="Transport mode")

    # list-tools
    list_parser = subparsers.add_parser("list-tools", help="List all registered MCP tools")
    list_parser.add_argument("--category", type=str, help="Filter by category (documents, knowledge, data, llm, architecture)")

    # inspect-tool
    inspect_parser = subparsers.add_parser("inspect-tool", help="Inspect tool metadata and input schema")
    inspect_parser.add_argument("name", type=str, help="Name of tool to inspect")

    # health
    subparsers.add_parser("health", help="Check system health and status")

    # config
    subparsers.add_parser("config", help="Display current configuration settings")

    # demo
    subparsers.add_parser("demo", help="Run end-to-end BFSI enterprise workflow demo")

    args = parser.parse_args()

    if not args.command or args.command == "server":
        mcp_server.run_stdio()

    elif args.command == "list-tools":
        tools = tool_registry.list_tools(category=args.category)
        print(f"\nRegistered MCP Tools ({len(tools)} total):\n" + "=" * 60)
        for t in tools:
            print(f"• [{t['category'].upper()}] {t['name']}\n  {t['description']}\n  Risk Level: {t['risk_level']}\n")

    elif args.command == "inspect-tool":
        meta = tool_registry.get_tool_metadata(args.name)
        if not meta:
            print(f"Error: Tool '{args.name}' not found.")
            sys.exit(1)
        print(json.dumps(meta, indent=2))

    elif args.command == "health":
        health_status = {
            "status": "healthy",
            "server": "Enterprise AI Toolkit MCP",
            "version": "0.1.0",
            "registered_tools": len(tool_registry.tools),
            "is_demo_mode": settings.is_demo_mode(),
            "llm_provider": settings.llm_provider,
        }
        print(json.dumps(health_status, indent=2))

    elif args.command == "config":
        res = mcp_resource_manager.get_resource("resource://enterprise-ai/configuration")
        print(json.dumps(res["content"], indent=2))

    elif args.command == "demo":
        run_e2e_demo()


def run_e2e_demo():
    print("\n=======================================================")
    print(" Running Enterprise AI Toolkit MCP - E2E BFSI Demo")
    print("=======================================================\n")

    doc_text = """
    Enterprise BFSI Compliance Update 2026:
    Pursuant to Section 4.2 of the Regulatory Risk Standards, all commercial credit agreements 
    exceeding $500,000 USD must enforce quarterly liquidity reporting and mandatory AES-256 GCM 
    encryption on stored borrower data.
    """

    print("Step 1: Extract Document...")
    step1 = tool_registry.execute_tool("extract_document", {"text_content": doc_text, "filename": "bfsi_compliance.txt"})
    print(f"✓ Extracted {step1['char_count']} chars, {step1['total_chunks']} chunks.\n")

    print("Step 2: Generate RAG Answer...")
    step2 = tool_registry.execute_tool("generate_rag_answer", {"question": "What is the encryption mandate for commercial agreements?"})
    print(f"✓ Answer: {step2['answer']}\n  Groundness: {step2['groundedness_score']}\n")

    print("Step 3: Query Knowledge Graph...")
    step3 = tool_registry.execute_tool("query_knowledge_graph", {"entity_id": "e-c1"})
    print(f"✓ Found {len(step3.get('nodes', []))} nodes, {len(step3.get('edges', []))} relationships.\n")

    print("Step 4: Generate & Validate SQL...")
    step4 = tool_registry.execute_tool("generate_sql", {"question": "What were the top 10 customers by balance?"})
    print(f"✓ Generated SQL: {step4['sql']}\n")

    print("Step 5: Execute SQL...")
    step5 = tool_registry.execute_tool("execute_sql", {"sql": step4['sql']})
    print(f"✓ Returned {step5['row_count']} rows.\n")

    print("Step 6: Design AI Solution Architecture...")
    step6 = tool_registry.execute_tool("design_ai_architecture", {"business_problem": "BFSI Regulatory Compliance Automation"})
    print(f"✓ Designed architecture using {step6['recommended_components']['primary_llm']}. Monthly Cost: ${step6['estimated_monthly_cost_usd']}\n")

    print("=======================================================")
    print(" E2E BFSI Demo Completed Successfully!")
    print("=======================================================\n")


if __name__ == "__main__":
    main()
