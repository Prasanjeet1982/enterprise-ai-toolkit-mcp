"""
Integration test running complete end-to-end BFSI workflow.
"""

from enterprise_ai_mcp.mcp.server import mcp_server


def test_e2e_mcp_bfsi_pipeline():
    # 1. Initialize
    init_resp = mcp_server.process_rpc_request({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {}
    })
    assert init_resp["result"]["serverInfo"]["name"] == "Enterprise AI Toolkit MCP"

    # 2. Extract Document
    doc_resp = mcp_server.process_rpc_request({
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/call",
        "params": {
            "name": "extract_document",
            "arguments": {
                "text_content": "Enterprise Regulatory Mandate: All commercial credit files require 7-year storage.",
                "filename": "reg_policy.txt"
            }
        }
    })
    assert not doc_resp["result"]["isError"]

    # 3. Generate RAG Answer
    rag_resp = mcp_server.process_rpc_request({
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {
            "name": "generate_rag_answer",
            "arguments": {
                "question": "What is the retention mandate for commercial credit files?"
            }
        }
    })
    assert not rag_resp["result"]["isError"]

    # 4. Generate & Execute SQL
    sql_resp = mcp_server.process_rpc_request({
        "jsonrpc": "2.0",
        "id": 4,
        "method": "tools/call",
        "params": {
            "name": "execute_sql",
            "arguments": {
                "sql": "SELECT COUNT(*) as customer_count FROM customers;"
            }
        }
    })
    assert not sql_resp["result"]["isError"]

    # 5. Design AI Architecture
    arch_resp = mcp_server.process_rpc_request({
        "jsonrpc": "2.0",
        "id": 5,
        "method": "tools/call",
        "params": {
            "name": "design_ai_architecture",
            "arguments": {
                "business_problem": "BFSI Regulatory Automation"
            }
        }
    })
    assert not arch_resp["result"]["isError"]
