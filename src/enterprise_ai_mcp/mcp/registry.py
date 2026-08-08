"""
Dynamic MCP Tool Registry.
Manages tool definitions, metadata, schemas, category grouping, and execution metrics.
"""

from dataclasses import dataclass, field
from typing import Dict, Any, Callable, List, Optional
import inspect


@dataclass
class ToolMetadata:
    name: str
    category: str
    description: str
    risk_level: str  # "LOW", "MEDIUM", "HIGH"
    requires_llm: bool = False
    requires_database: bool = False
    input_schema: Dict[str, Any] = field(default_factory=dict)
    output_schema: Dict[str, Any] = field(default_factory=dict)
    enabled: bool = True


class ToolRegistry:
    def __init__(self):
        self.tools: Dict[str, ToolMetadata] = {}
        self.handlers: Dict[str, Callable] = {}

    def register(
        self,
        name: str,
        handler: Callable,
        category: str,
        description: str,
        risk_level: str = "LOW",
        requires_llm: bool = False,
        requires_database: bool = False,
        input_schema: Optional[Dict[str, Any]] = None,
        output_schema: Optional[Dict[str, Any]] = None,
    ):
        schema = input_schema or self._generate_input_schema(handler)
        out_schema = output_schema or {"type": "object", "description": "JSON tool execution response"}

        meta = ToolMetadata(
            name=name,
            category=category,
            description=description,
            risk_level=risk_level,
            requires_llm=requires_llm,
            requires_database=requires_database,
            input_schema=schema,
            output_schema=out_schema,
            enabled=True,
        )
        self.tools[name] = meta
        self.handlers[name] = handler

    def _generate_input_schema(self, handler: Callable) -> Dict[str, Any]:
        sig = inspect.signature(handler)
        properties = {}
        required = []

        for p_name, param in sig.parameters.items():
            param_type = "string"
            if param.annotation == int:
                param_type = "integer"
            elif param.annotation == float:
                param_type = "number"
            elif param.annotation == bool:
                param_type = "boolean"
            elif param.annotation in [dict, Dict[str, Any]]:
                param_type = "object"

            properties[p_name] = {"type": param_type, "description": f"Parameter {p_name}"}
            if param.default == inspect.Parameter.empty:
                required.append(p_name)

        return {
            "type": "object",
            "properties": properties,
            "required": required,
        }

    def unregister(self, name: str):
        if name in self.tools:
            del self.tools[name]
        if name in self.handlers:
            del self.handlers[name]

    def set_enabled(self, name: str, enabled: bool):
        if name in self.tools:
            self.tools[name].enabled = enabled

    def list_tools(self, category: Optional[str] = None) -> List[Dict[str, Any]]:
        results = []
        for meta in self.tools.values():
            if not meta.enabled:
                continue
            if category and meta.category.lower() != category.lower():
                continue
            results.append({
                "name": meta.name,
                "category": meta.category,
                "description": meta.description,
                "risk_level": meta.risk_level,
                "requires_llm": meta.requires_llm,
                "requires_database": meta.requires_database,
                "input_schema": meta.input_schema,
            })
        return results

    def get_tool_metadata(self, name: str) -> Optional[Dict[str, Any]]:
        meta = self.tools.get(name)
        if not meta:
            return None
        return {
            "name": meta.name,
            "category": meta.category,
            "description": meta.description,
            "risk_level": meta.risk_level,
            "requires_llm": meta.requires_llm,
            "requires_database": meta.requires_database,
            "input_schema": meta.input_schema,
            "output_schema": meta.output_schema,
            "enabled": meta.enabled,
        }

    def execute_tool(self, name: str, kwargs: Dict[str, Any]) -> Any:
        if name not in self.tools or not self.tools[name].enabled:
            raise KeyError(f"Tool '{name}' is not registered or is disabled.")
        handler = self.handlers[name]
        return handler(**kwargs)


tool_registry = ToolRegistry()
