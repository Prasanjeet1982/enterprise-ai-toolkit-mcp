"""
Metrics collector for MCP tool calls and performance tracking.
"""

import time
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional


@dataclass
class ToolExecutionMetric:
    tool_name: str
    execution_time_ms: float
    success: bool
    error_message: Optional[str] = None
    cost_usd: float = 0.0
    tokens_used: int = 0
    timestamp: float = field(default_factory=time.time)


class MetricsCollector:
    def __init__(self):
        self.metrics: List[ToolExecutionMetric] = []

    def record_execution(
        self,
        tool_name: str,
        duration_ms: float,
        success: bool,
        error: Optional[str] = None,
        cost_usd: float = 0.0,
        tokens_used: int = 0,
    ) -> ToolExecutionMetric:
        metric = ToolExecutionMetric(
            tool_name=tool_name,
            execution_time_ms=round(duration_ms, 2),
            success=success,
            error_message=error,
            cost_usd=round(cost_usd, 6),
            tokens_used=tokens_used,
        )
        self.metrics.append(metric)
        return metric

    def get_summary(self) -> Dict[str, Any]:
        total_calls = len(self.metrics)
        successful_calls = sum(1 for m in self.metrics if m.success)
        failed_calls = total_calls - successful_calls
        avg_latency = (
            sum(m.execution_time_ms for m in self.metrics) / total_calls
            if total_calls > 0
            else 0.0
        )
        total_cost = sum(m.cost_usd for m in self.metrics)
        total_tokens = sum(m.tokens_used for m in self.metrics)

        tool_breakdown: Dict[str, Dict[str, Any]] = {}
        for m in self.metrics:
            if m.tool_name not in tool_breakdown:
                tool_breakdown[m.tool_name] = {
                    "calls": 0,
                    "errors": 0,
                    "total_ms": 0.0,
                    "total_cost_usd": 0.0,
                }
            tb = tool_breakdown[m.tool_name]
            tb["calls"] += 1
            if not m.success:
                tb["errors"] += 1
            tb["total_ms"] += m.execution_time_ms
            tb["total_cost_usd"] += m.cost_usd

        for name, tb in tool_breakdown.items():
            tb["avg_latency_ms"] = round(tb["total_ms"] / tb["calls"], 2)
            tb["total_cost_usd"] = round(tb["total_cost_usd"], 6)

        return {
            "total_calls": total_calls,
            "successful_calls": successful_calls,
            "failed_calls": failed_calls,
            "avg_latency_ms": round(avg_latency, 2),
            "total_cost_usd": round(total_cost, 6),
            "total_tokens_used": total_tokens,
            "by_tool": tool_breakdown,
        }


metrics_collector = MetricsCollector()
