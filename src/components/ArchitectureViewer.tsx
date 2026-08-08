import React, { useState } from "react";
import { Cpu, DollarSign, Layers, CheckCircle2, ShieldCheck, Sparkles } from "lucide-react";

export const ArchitectureViewer: React.FC = () => {
  const [businessProblem, setBusinessProblem] = useState("Automated Insurance Claim Verification System");
  const [volume, setVolume] = useState("50,000 documents/month");
  const [archResult, setArchResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  const handleDesign = async () => {
    setLoading(true);
    try {
      const res = await fetch("/api/mcp/call", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          tool: "design_ai_architecture",
          arguments: { business_problem: businessProblem, expected_volume: volume },
        }),
      });
      const data = await res.json();
      setArchResult(data.data);
    } catch (err: any) {
      alert("Error: " + err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 space-y-6">
        <div>
          <h2 className="text-xl font-bold text-white flex items-center space-x-2">
            <Cpu className="w-5 h-5 text-indigo-400" />
            <span>Enterprise AI Architecture Designer</span>
          </h2>
          <p className="text-xs text-slate-400 mt-1">
            Generates end-to-end cloud AI solution blueprints, component stacks, security guidelines, and TCO cost estimates.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="text-xs font-semibold text-slate-300">Business Problem / Use Case</label>
            <input
              type="text"
              value={businessProblem}
              onChange={(e) => setBusinessProblem(e.target.value)}
              className="w-full mt-1 bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-xs text-slate-200 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            />
          </div>

          <div>
            <label className="text-xs font-semibold text-slate-300">Expected Monthly Volume</label>
            <input
              type="text"
              value={volume}
              onChange={(e) => setVolume(e.target.value)}
              className="w-full mt-1 bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-xs text-slate-200 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            />
          </div>
        </div>

        <button
          onClick={handleDesign}
          disabled={loading}
          className="bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold py-2.5 px-5 rounded-lg shadow flex items-center space-x-2"
        >
          <Sparkles className="w-4 h-4" />
          <span>{loading ? "Designing Solution..." : "Generate AI Architecture Blueprint"}</span>
        </button>
      </div>

      {archResult && (
        <div className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="bg-slate-900 p-5 rounded-xl border border-slate-800 space-y-2">
              <span className="text-xs text-slate-400">Primary LLM</span>
              <p className="text-lg font-bold text-indigo-300">{archResult.recommended_components?.primary_llm}</p>
            </div>
            <div className="bg-slate-900 p-5 rounded-xl border border-slate-800 space-y-2">
              <span className="text-xs text-slate-400">Vector Database</span>
              <p className="text-lg font-bold text-emerald-300">{archResult.recommended_components?.vector_database}</p>
            </div>
            <div className="bg-slate-900 p-5 rounded-xl border border-slate-800 space-y-2">
              <span className="text-xs text-slate-400">Estimated Monthly TCO</span>
              <p className="text-lg font-bold text-amber-300">${archResult.estimated_monthly_cost_usd?.toLocaleString()}/mo</p>
            </div>
          </div>

          {/* Mermaid Diagram Code / Visual */}
          <div className="bg-slate-950 border border-slate-800 rounded-2xl p-6 space-y-3">
            <h3 className="text-xs font-bold text-slate-300 uppercase tracking-wider font-mono">Mermaid Architecture Diagram</h3>
            <pre className="text-xs font-mono text-indigo-300 bg-slate-900/60 p-4 rounded-xl overflow-x-auto">
              {archResult.mermaid_architecture}
            </pre>
          </div>
        </div>
      )}
    </div>
  );
};
