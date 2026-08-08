"""
Unit tests for MCP Server and JSON-RPC protocol handling.
"""

def test_mcp_initialize(server):
    req = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {}
    }
    resp = server.process_rpc_request(req)
    assert resp["id"] == 1
    assert resp["result"]["serverInfo"]["name"] == "Enterprise AI Toolkit MCP"
    assert "capabilities" in resp["result"]


def test_mcp_tools_list(server):
    req = {
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/list",
    }
    resp = server.process_rpc_request(req)
    tools = resp["result"]["tools"]
    assert len(tools) >= 16
    tool_names = [t["name"] for t in tools]
    assert "extract_document" in tool_names
    assert "generate_rag_answer" in tool_names
    assert "generate_sql" in tool_names
    assert "design_ai_architecture" in tool_names


def test_mcp_tool_execution(server):
    req = {
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {
            "name": "estimate_llm_cost",
            "arguments": {
                "model": "gemini-2.5-flash",
                "input_tokens": 10000,
                "output_tokens": 2000,
            }
        }
    }
    resp = server.process_rpc_request(req)
    assert not resp["result"]["isError"]
    content = resp["result"]["content"][0]["text"]
    assert "cost_per_request_usd" in content
