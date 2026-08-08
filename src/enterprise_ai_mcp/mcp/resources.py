"""
MCP Resources provider.
Exposes resource URIs:
- resource://enterprise-ai/catalog
- resource://enterprise-ai/configuration
- resource://enterprise-ai/model-registry
- resource://enterprise-ai/tool-metrics
"""

from typing import Dict, Any, List
from .registry import tool_registry
from ..config import settings
from ..observability import metrics_collector


class MCPResourceManager:
    @staticmethod
    def get_resource(uri: str) -> Dict[str, Any]:
        if uri == "resource://enterprise-ai/catalog":
            return {
                "uri": uri,
                "mimeType": "application/json",
                "name": "Enterprise AI Capabilities Catalog",
                "content": {
                    "server": "Enterprise AI Toolkit MCP",
                    "version": "0.1.0",
                    "categories": ["documents", "knowledge", "data", "llm", "architecture"],
                    "total_tools": len(tool_registry.tools),
                    "tools": tool_registry.list_tools(),
                },
            }

        elif uri == "resource://enterprise-ai/configuration":
            return {
                "uri": uri,
                "mimeType": "application/json",
                "name": "Server Configuration",
                "content": {
                    "environment": settings.environment,
                    "llm_provider": settings.llm_provider,
                    "is_demo_mode": settings.is_demo_mode(),
                    "vector_store": settings.vector_store_type,
                    "database_url": settings.database_url,
                    "mcp_host": settings.mcp_host,
                    "mcp_port": settings.mcp_port,
                },
            }

        elif uri == "resource://enterprise-ai/model-registry":
            return {
                "uri": uri,
                "mimeType": "application/json",
                "name": "LLM & Embedding Model Registry",
                "content": {
                    "models": [
                        {"id": "gemini-2.5-flash", "provider": "Google", "type": "chat/reasoning", "context": 1000000},
                        {"id": "gemini-2.5-pro", "provider": "Google", "type": "multimodal/reasoning", "context": 2000000},
                        {"id": "text-embedding-004", "provider": "Google", "type": "embedding", "dimensions": 768},
                        {"id": "gpt-4o-mini", "provider": "OpenAI", "type": "chat", "context": 128000},
                        {"id": "claude-3-5-sonnet", "provider": "Anthropic", "type": "chat", "context": 200000},
                    ]
                },
            }

        elif uri == "resource://enterprise-ai/tool-metrics":
            return {
                "uri": uri,
                "mimeType": "application/json",
                "name": "Tool Performance Metrics",
                "content": metrics_collector.get_summary(),
            }

        else:
            return {
                "uri": uri,
                "error": f"Resource URI '{uri}' not found.",
                "available_resources": [
                    "resource://enterprise-ai/catalog",
                    "resource://enterprise-ai/configuration",
                    "resource://enterprise-ai/model-registry",
                    "resource://enterprise-ai/tool-metrics",
                ],
            }


mcp_resource_manager = MCPResourceManager()
