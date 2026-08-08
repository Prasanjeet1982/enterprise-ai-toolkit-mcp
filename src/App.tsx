import React, { useState, useEffect } from "react";
import { Navbar } from "./components/Navbar";
import { ToolExplorer } from "./components/ToolExplorer";
import { E2EDemoRunner } from "./components/E2EDemoRunner";
import { ArchitectureViewer } from "./components/ArchitectureViewer";
import { ResourcesPrompts } from "./components/ResourcesPrompts";
import { MetricsDashboard } from "./components/MetricsDashboard";
import { MCPTool, MCPHealth } from "./types";

export function App() {
  const [activeTab, setActiveTab] = useState<string>("explorer");
  const [tools, setTools] = useState<MCPTool[]>([]);
  const [health, setHealth] = useState<MCPHealth | null>(null);
  const [loading, setLoading] = useState<boolean>(true);

  useEffect(() => {
    // Fetch Server Health
    fetch("/api/mcp/health")
      .then((res) => res.json())
      .then((data) => setHealth(data))
      .catch((err) => console.error("Health fetch error:", err));

    // Fetch Tools
    fetch("/api/mcp/tools")
      .then((res) => res.json())
      .then((data) => {
        setTools(data);
        setLoading(false);
      })
      .catch((err) => {
        console.error("Tools fetch error:", err);
        setLoading(false);
      });
  }, []);

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 font-sans antialiased selection:bg-indigo-500 selection:text-white">
      <Navbar activeTab={activeTab} setActiveTab={setActiveTab} health={health} />

      <main className="pb-16">
        {loading ? (
          <div className="flex flex-col items-center justify-center h-96 space-y-4">
            <div className="w-8 h-8 border-3 border-indigo-500 border-t-transparent rounded-full animate-spin"></div>
            <p className="text-sm font-mono text-slate-400">Loading Enterprise MCP Server Capabilities...</p>
          </div>
        ) : (
          <>
            {activeTab === "explorer" && <ToolExplorer tools={tools} />}
            {activeTab === "demo" && <E2EDemoRunner />}
            {activeTab === "architecture" && <ArchitectureViewer />}
            {activeTab === "resources" && <ResourcesPrompts />}
            {activeTab === "metrics" && <MetricsDashboard health={health} />}
          </>
        )}
      </main>
    </div>
  );
}

export default App;
