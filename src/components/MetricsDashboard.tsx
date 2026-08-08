import React, { useState, useEffect } from "react";
import { Activity, ShieldCheck, Zap, DollarSign, Clock } from "lucide-react";
import { MCPHealth } from "../types";

interface MetricsProps {
  health: MCPHealth | null;
}

export const MetricsDashboard: React.FC<MetricsProps> = ({ health }) => {
  const [metrics, setMetrics] = useState<any>(null);

  useEffect(() => {
    fetch("/api/mcp/resources?uri=resource%3A%2F%2Fenterprise-ai%2Ftool-metrics")
      .then((res) => res.json())
      .then((data) => setMetrics(data))
      .catch((err) => console.error(err));
  }, []);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="bg-slate-900 border border-slate-800 rounded-xl p-5 space-y-2">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-xs font-semibold">Registered Tools</span>
            <Activity className="w-4 h-4 text-indigo-400" />
          </div>
          <p className="text-2xl font-bold text-white">{health?.registered_tools || 16}</p>
        </div>

        <div className="bg-slate-900 border border-slate-800 rounded-xl p-5 space-y-2">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-xs font-semibold">Server Health Status</span>
            <ShieldCheck className="w-4 h-4 text-emerald-400" />
          </div>
          <p className="text-2xl font-bold text-emerald-400 uppercase">{health?.status || "HEALTHY"}</p>
        </div>

        <div className="bg-slate-900 border border-slate-800 rounded-xl p-5 space-y-2">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-xs font-semibold">Active LLM Mode</span>
            <Zap className="w-4 h-4 text-amber-400" />
          </div>
          <p className="text-xl font-bold text-amber-300">
            {health?.is_demo_mode ? "Mock LLM (Offline)" : "Gemini 2.5 Flash"}
          </p>
        </div>

        <div className="bg-slate-900 border border-slate-800 rounded-xl p-5 space-y-2">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-xs font-semibold">Protocol Specs</span>
            <Clock className="w-4 h-4 text-blue-400" />
          </div>
          <p className="text-lg font-mono font-bold text-slate-200">2024-11-05</p>
        </div>
      </div>

      {/* Metrics Table */}
      {metrics && (
        <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 space-y-4">
          <h2 className="text-sm font-bold text-slate-300 uppercase tracking-wider font-mono">
            Recorded Tool Metrics
          </h2>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs font-mono text-slate-300">
              <thead className="border-b border-slate-800 text-slate-500 uppercase bg-slate-950/50">
                <tr>
                  <th className="py-3 px-4">Tool Name</th>
                  <th className="py-3 px-4">Invocations</th>
                  <th className="py-3 px-4">Errors</th>
                  <th className="py-3 px-4">Avg Latency</th>
                  <th className="py-3 px-4">Est. Cost (USD)</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/60">
                {Object.entries(metrics.tools || {}).map(([name, data]: [string, any]) => (
                  <tr key={name} className="hover:bg-slate-800/40">
                    <td className="py-3 px-4 font-bold text-indigo-300">{name}</td>
                    <td className="py-3 px-4">{data.calls}</td>
                    <td className="py-3 px-4 text-rose-400">{data.errors}</td>
                    <td className="py-3 px-4">{data.avg_latency_ms} ms</td>
                    <td className="py-3 px-4">${data.total_cost_usd}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
};
