import React, { useState } from "react";
import { Sparkles, Play, CheckCircle, Terminal, Layers, FileText, Database, ShieldCheck, ArrowRight } from "lucide-react";

export const E2EDemoRunner: React.FC = () => {
  const [running, setRunning] = useState(false);
  const [logOutput, setLogOutput] = useState<string | null>(null);

  const steps = [
    { title: "Document Intelligence", desc: "extract_document: Parse regulatory policy PDF/text", icon: FileText },
    { title: "RAG & Grounding", desc: "generate_rag_answer: Retrieve vector context & cite sources", icon: Sparkles },
    { title: "Knowledge Graph", desc: "query_knowledge_graph: Traverse entity-relationship graph", icon: Layers },
    { title: "SQL Generation", desc: "generate_sql: NL-to-SQL translation with safety guard", icon: Database },
    { title: "SQL Execution", desc: "execute_sql: Safe read-only execution against SQLite DB", icon: ShieldCheck },
    { title: "AI Architecture", desc: "design_ai_architecture: Recommend Cloud architecture & cost", icon: Terminal },
  ];

  const handleRunDemo = async () => {
    setRunning(true);
    setLogOutput(null);

    try {
      const response = await fetch("/api/mcp/demo-workflow", {
        method: "POST",
      });
      const data = await response.json();
      setLogOutput(data.log_output || JSON.stringify(data, null, 2));
    } catch (err: any) {
      setLogOutput("Error executing workflow: " + err.message);
    } finally {
      setRunning(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      {/* Banner */}
      <div className="bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 border border-indigo-500/30 rounded-2xl p-8 shadow-xl relative overflow-hidden">
        <div className="relative z-10 max-w-3xl space-y-4">
          <div className="inline-flex items-center space-x-2 bg-indigo-500/20 text-indigo-300 font-semibold text-xs px-3 py-1 rounded-full border border-indigo-500/30">
            <Sparkles className="w-3.5 h-3.5" />
            <span>Enterprise BFSI Use-Case Demo</span>
          </div>
          <h2 className="text-3xl font-extrabold text-white tracking-tight">
            End-to-End Multi-Tool MCP Orchestration
          </h2>
          <p className="text-slate-300 text-sm leading-relaxed">
            Demonstrates how an AI Agent orchestrates 6 distinct MCP tools sequentially to process regulatory documents, answer grounded RAG questions, query relational data, and generate cloud architecture proposals.
          </p>

          <button
            onClick={handleRunDemo}
            disabled={running}
            className="bg-indigo-600 hover:bg-indigo-500 text-white font-bold py-3 px-6 rounded-xl shadow-lg flex items-center space-x-2 transition-all disabled:opacity-50"
          >
            {running ? (
              <>
                <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                <span>Executing E2E Python MCP Workflow...</span>
              </>
            ) : (
              <>
                <Play className="w-5 h-5 fill-current" />
                <span>Run Complete E2E BFSI Workflow</span>
              </>
            )}
          </button>
        </div>
      </div>

      {/* Workflow Steps Visualizer */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {steps.map((step, idx) => {
          const Icon = step.icon;
          return (
            <div
              key={idx}
              className="bg-slate-900/60 border border-slate-800 rounded-xl p-5 hover:border-slate-700 transition-all space-y-3"
            >
              <div className="flex items-center justify-between">
                <div className="p-2.5 bg-indigo-500/10 text-indigo-400 rounded-lg">
                  <Icon className="w-5 h-5" />
                </div>
                <span className="text-xs font-mono font-bold text-slate-500">STEP 0{idx + 1}</span>
              </div>
              <h3 className="font-bold text-slate-100 text-sm">{step.title}</h3>
              <p className="text-xs text-slate-400 font-mono">{step.desc}</p>
            </div>
          );
        })}
      </div>

      {/* Execution Console Output */}
      {logOutput && (
        <div className="bg-slate-950 border border-slate-800 rounded-2xl p-6 space-y-3 shadow-inner">
          <div className="flex items-center justify-between border-b border-slate-800 pb-3">
            <span className="text-xs font-bold text-emerald-400 font-mono flex items-center space-x-2">
              <CheckCircle className="w-4 h-4" />
              <span>Python MCP Server Execution Trace</span>
            </span>
          </div>

          <pre className="text-xs font-mono text-slate-300 overflow-x-auto leading-relaxed max-h-96">
            {logOutput}
          </pre>
        </div>
      )}
    </div>
  );
};
