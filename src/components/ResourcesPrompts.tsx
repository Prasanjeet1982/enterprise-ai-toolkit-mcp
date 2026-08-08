import React, { useState, useEffect } from "react";
import { Database, FileCode, CheckCircle2, Copy } from "lucide-react";
import { MCPPrompt } from "../types";

export const ResourcesPrompts: React.FC = () => {
  const [prompts, setPrompts] = useState<MCPPrompt[]>([]);
  const [selectedUri, setSelectedUri] = useState<string>("resource://enterprise-ai/catalog");
  const [resourceData, setResourceData] = useState<any>(null);

  const resourceUris = [
    { uri: "resource://enterprise-ai/catalog", label: "Tool Catalog Resource" },
    { uri: "resource://enterprise-ai/configuration", label: "Server Configuration Resource" },
    { uri: "resource://enterprise-ai/model-registry", label: "LLM Model Registry Resource" },
    { uri: "resource://enterprise-ai/tool-metrics", label: "Tool Metrics Resource" },
  ];

  useEffect(() => {
    fetch("/api/mcp/prompts")
      .then((res) => res.json())
      .then((data) => setPrompts(data))
      .catch((err) => console.error(err));

    fetchResource(selectedUri);
  }, []);

  const fetchResource = (uri: string) => {
    setSelectedUri(uri);
    fetch(`/api/mcp/resources?uri=${encodeURIComponent(uri)}`)
      .then((res) => res.json())
      .then((data) => setResourceData(data))
      .catch((err) => console.error(err));
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      {/* Resources Explorer */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 space-y-4">
        <div className="flex items-center space-x-2">
          <Database className="w-5 h-5 text-indigo-400" />
          <h2 className="text-lg font-bold text-white">MCP Resources Explorer</h2>
        </div>

        <div className="flex flex-wrap gap-2">
          {resourceUris.map((r) => (
            <button
              key={r.uri}
              onClick={() => fetchResource(r.uri)}
              className={`px-3 py-1.5 rounded-lg text-xs font-mono transition-all ${
                selectedUri === r.uri
                  ? "bg-indigo-600 text-white font-bold"
                  : "bg-slate-800 text-slate-300 hover:bg-slate-700"
              }`}
            >
              {r.label}
            </button>
          ))}
        </div>

        <pre className="bg-slate-950 border border-slate-800 rounded-xl p-4 text-xs font-mono text-emerald-400 overflow-x-auto max-h-80 leading-relaxed">
          {JSON.stringify(resourceData, null, 2)}
        </pre>
      </div>

      {/* Prompts Explorer */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 space-y-4">
        <div className="flex items-center space-x-2">
          <FileCode className="w-5 h-5 text-indigo-400" />
          <h2 className="text-lg font-bold text-white">MCP Standardized Prompts ({prompts.length})</h2>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {prompts.map((p) => (
            <div key={p.name} className="bg-slate-950 border border-slate-800 rounded-xl p-4 space-y-2">
              <h3 className="font-mono font-bold text-indigo-300 text-sm">{p.name}</h3>
              <p className="text-xs text-slate-400">{p.description}</p>
              <div className="flex flex-wrap gap-1 pt-1">
                {p.arguments?.map((a) => (
                  <span key={a.name} className="text-[10px] bg-slate-800 text-slate-300 px-2 py-0.5 rounded font-mono">
                    ${a.name}
                  </span>
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
