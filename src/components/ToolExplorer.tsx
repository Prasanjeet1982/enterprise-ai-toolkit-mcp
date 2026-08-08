import React, { useState } from "react";
import { MCPTool } from "../types";
import { DEFAULT_TOOL_INPUTS } from "../utils/defaultPayloads";
import { Play, Sparkles, CheckCircle2, AlertCircle, Clock, ShieldAlert, FileCode } from "lucide-react";

interface ToolExplorerProps {
  tools: MCPTool[];
}

export const ToolExplorer: React.FC<ToolExplorerProps> = ({ tools }) => {
  const [selectedCategory, setSelectedCategory] = useState<string>("all");
  const [searchQuery, setSearchQuery] = useState<string>("");
  const [selectedTool, setSelectedTool] = useState<MCPTool | null>(tools[0] || null);
  const [payloadJson, setPayloadJson] = useState<string>(
    JSON.stringify(DEFAULT_TOOL_INPUTS[tools[0]?.name] || {}, null, 2)
  );
  const [executionResult, setExecutionResult] = useState<any>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [executionTime, setExecutionTime] = useState<number | null>(null);

  const categories = [
    { id: "all", label: "All Tools (16)" },
    { id: "documents", label: "Document Tools (3)" },
    { id: "knowledge", label: "Knowledge Tools (3)" },
    { id: "data", label: "Data Tools (4)" },
    { id: "llm", label: "LLM Tools (4)" },
    { id: "architecture", label: "Architecture Tools (2)" },
  ];

  const filteredTools = tools.filter((t) => {
    const matchesCategory = selectedCategory === "all" || t.category === selectedCategory;
    const matchesSearch =
      t.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
      t.description.toLowerCase().includes(searchQuery.toLowerCase());
    return matchesCategory && matchesSearch;
  });

  const handleSelectTool = (tool: MCPTool) => {
    setSelectedTool(tool);
    setExecutionResult(null);
    setExecutionTime(null);
    const defaultArgs = DEFAULT_TOOL_INPUTS[tool.name] || {};
    setPayloadJson(JSON.stringify(defaultArgs, null, 2));
  };

  const handleExecute = async () => {
    if (!selectedTool) return;
    setLoading(true);
    setExecutionResult(null);
    const startTime = performance.now();

    try {
      let args = {};
      try {
        args = JSON.parse(payloadJson);
      } catch (err) {
        alert("Invalid JSON payload format");
        setLoading(false);
        return;
      }

      const response = await fetch("/api/mcp/call", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ tool: selectedTool.name, arguments: args }),
      });

      const resData = await response.json();
      const endTime = performance.now();
      setExecutionTime(Math.round(endTime - startTime));
      setExecutionResult(resData);
    } catch (err: any) {
      setExecutionResult({ success: false, error: err.message });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-6">
      {/* Search & Category Filter Header */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 bg-slate-900/60 p-4 rounded-xl border border-slate-800">
        <div className="flex flex-wrap gap-2">
          {categories.map((c) => (
            <button
              key={c.id}
              onClick={() => setSelectedCategory(c.id)}
              className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${
                selectedCategory === c.id
                  ? "bg-indigo-600 text-white shadow-sm"
                  : "bg-slate-800 text-slate-300 hover:bg-slate-700"
              }`}
            >
              {c.label}
            </button>
          ))}
        </div>

        <input
          type="text"
          placeholder="Search MCP tools..."
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          className="bg-slate-800 border border-slate-700 rounded-lg px-3 py-1.5 text-xs text-slate-200 placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-indigo-500 w-full md:w-64"
        />
      </div>

      {/* Main Grid: Left sidebar tool list + Right detail explorer */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Tool List Column */}
        <div className="lg:col-span-5 space-y-2 max-h-[750px] overflow-y-auto pr-1">
          {filteredTools.map((t) => {
            const isSelected = selectedTool?.name === t.name;
            return (
              <div
                key={t.name}
                onClick={() => handleSelectTool(t)}
                className={`p-4 rounded-xl border cursor-pointer transition-all ${
                  isSelected
                    ? "bg-slate-800 border-indigo-500/80 shadow-md ring-1 ring-indigo-500/30"
                    : "bg-slate-900/40 border-slate-800/80 hover:border-slate-700 hover:bg-slate-800/50"
                }`}
              >
                <div className="flex items-center justify-between mb-2">
                  <div className="flex items-center space-x-2">
                    <span className="font-mono text-sm font-bold text-indigo-300">{t.name}</span>
                  </div>
                  <div className="flex items-center space-x-2">
                    <span
                      className={`text-[10px] font-bold px-2 py-0.5 rounded-full ${
                        t.risk_level === "HIGH"
                          ? "bg-rose-500/20 text-rose-300 border border-rose-500/30"
                          : t.risk_level === "MEDIUM"
                          ? "bg-amber-500/20 text-amber-300 border border-amber-500/30"
                          : "bg-emerald-500/20 text-emerald-300 border border-emerald-500/30"
                      }`}
                    >
                      {t.risk_level} RISK
                    </span>
                    <span className="text-[10px] font-medium bg-slate-800 text-slate-400 px-2 py-0.5 rounded uppercase">
                      {t.category}
                    </span>
                  </div>
                </div>
                <p className="text-xs text-slate-400 line-clamp-2">{t.description}</p>
              </div>
            );
          })}
        </div>

        {/* Tool Detail & Test Console */}
        <div className="lg:col-span-7 bg-slate-900 border border-slate-800 rounded-2xl p-6 flex flex-col space-y-6">
          {selectedTool ? (
            <>
              {/* Tool Header */}
              <div className="border-b border-slate-800 pb-4">
                <div className="flex items-center justify-between">
                  <h2 className="text-xl font-bold font-mono text-white flex items-center space-x-2">
                    <span>{selectedTool.name}</span>
                  </h2>
                  <button
                    onClick={() => {
                      const args = DEFAULT_TOOL_INPUTS[selectedTool.name] || {};
                      setPayloadJson(JSON.stringify(args, null, 2));
                    }}
                    className="text-xs bg-slate-800 hover:bg-slate-700 text-indigo-300 px-2.5 py-1.5 rounded-lg border border-slate-700 font-medium flex items-center space-x-1"
                  >
                    <Sparkles className="w-3.5 h-3.5" />
                    <span>Auto-Fill Sample</span>
                  </button>
                </div>
                <p className="text-sm text-slate-300 mt-2">{selectedTool.description}</p>
              </div>

              {/* JSON Input Editor */}
              <div className="space-y-2">
                <div className="flex items-center justify-between">
                  <label className="text-xs font-semibold text-slate-300 flex items-center space-x-1.5">
                    <FileCode className="w-4 h-4 text-indigo-400" />
                    <span>MCP Tool Input Parameters (JSON)</span>
                  </label>
                </div>
                <textarea
                  value={payloadJson}
                  onChange={(e) => setPayloadJson(e.target.value)}
                  rows={7}
                  className="w-full bg-slate-950 font-mono text-xs text-emerald-400 border border-slate-800 rounded-xl p-3 focus:outline-none focus:ring-2 focus:ring-indigo-500 leading-relaxed resize-none"
                />
              </div>

              {/* Action Button */}
              <button
                onClick={handleExecute}
                disabled={loading}
                className="w-full bg-gradient-to-r from-indigo-600 to-blue-600 hover:from-indigo-500 hover:to-blue-500 text-white font-semibold py-2.5 px-4 rounded-xl shadow-lg flex items-center justify-center space-x-2 transition-all disabled:opacity-50"
              >
                {loading ? (
                  <>
                    <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                    <span>Invoking MCP Tool via Server...</span>
                  </>
                ) : (
                  <>
                    <Play className="w-4 h-4 fill-current" />
                    <span>Execute MCP Tool</span>
                  </>
                )}
              </button>

              {/* Execution Result Box */}
              {executionResult && (
                <div className="space-y-2 pt-2 border-t border-slate-800">
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-semibold text-slate-300 flex items-center space-x-1.5">
                      {executionResult.success ? (
                        <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                      ) : (
                        <AlertCircle className="w-4 h-4 text-rose-400" />
                      )}
                      <span>Execution Result</span>
                    </span>

                    {executionTime !== null && (
                      <span className="text-[11px] font-mono text-slate-400 flex items-center space-x-1 bg-slate-800 px-2 py-0.5 rounded">
                        <Clock className="w-3 h-3 text-indigo-400" />
                        <span>{executionTime} ms</span>
                      </span>
                    )}
                  </div>

                  <pre className="bg-slate-950 border border-slate-800 rounded-xl p-4 text-xs font-mono text-slate-200 overflow-x-auto max-h-80 leading-relaxed">
                    {JSON.stringify(executionResult.data || executionResult, null, 2)}
                  </pre>
                </div>
              )}
            </>
          ) : (
            <div className="flex items-center justify-center h-64 text-slate-500 text-sm">
              Select an MCP tool from the left list to test.
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
