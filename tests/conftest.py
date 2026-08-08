"""
Pytest Fixtures for Enterprise AI Toolkit MCP.
"""

import pytest
from enterprise_ai_mcp.mcp.registry import ToolRegistry, tool_registry
from enterprise_ai_mcp.mcp.server import MCPServer, mcp_server


@pytest.fixture
def registry():
    return tool_registry


@pytest.fixture
def server():
    return mcp_server
