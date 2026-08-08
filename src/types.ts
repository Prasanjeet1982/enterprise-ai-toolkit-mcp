export interface MCPTool {
  name: string;
  category: "documents" | "knowledge" | "data" | "llm" | "architecture";
  description: string;
  risk_level: "LOW" | "MEDIUM" | "HIGH";
  requires_llm?: boolean;
  requires_database?: boolean;
  input_schema?: {
    type: string;
    properties?: Record<string, { type: string; description: string }>;
    required?: string[];
  };
}

export interface MCPHealth {
  status: string;
  server: string;
  version: string;
  registered_tools: number;
  is_demo_mode: boolean;
  llm_provider: string;
}

export interface MCPResource {
  uri: string;
  name: string;
  mimeType?: string;
  content?: any;
}

export interface MCPPrompt {
  name: string;
  description: string;
  arguments: { name: string; description: string; required?: boolean }[];
}

export interface ExecutionMetric {
  total_calls: number;
  successful_calls: number;
  failed_calls: number;
  avg_latency_ms: number;
  total_cost_usd: number;
  total_tokens_used: number;
  by_tool: Record<string, {
    calls: number;
    errors: number;
    avg_latency_ms: number;
    total_cost_usd: number;
  }>;
}
