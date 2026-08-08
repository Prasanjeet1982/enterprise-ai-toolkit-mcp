import express from "express";
import path from "path";
import { exec } from "child_process";
import { promisify } from "util";
import { createServer as createViteServer } from "vite";

const execAsync = promisify(exec);
const app = express();
const PORT = 3000;

app.use(express.json({ limit: "10mb" }));

// Helper to execute Python MCP commands cleanly
async function runPythonMcp(rpcRequest: any): Promise<any> {
  const inputJson = JSON.stringify(rpcRequest).replace(/"/g, '\\"');
  const pyCmd = `python3 -c "import json; from enterprise_ai_mcp.mcp.server import mcp_server; req = json.loads('''${JSON.stringify(
    rpcRequest
  )}'''); resp = mcp_server.process_rpc_request(req); print(json.dumps(resp))"`;

  try {
    const { stdout } = await execAsync(pyCmd, { cwd: process.cwd() });
    return JSON.parse(stdout.trim());
  } catch (err: any) {
    console.error("Python MCP Error:", err);
    return {
      jsonrpc: "2.0",
      id: rpcRequest.id || null,
      error: { code: -32603, message: err.message || "Internal Python MCP error" },
    };
  }
}

// MCP API Routes
app.get("/api/mcp/health", async (req, res) => {
  try {
    const { stdout } = await execAsync("python3 -m enterprise_ai_mcp health", {
      cwd: process.cwd(),
    });
    res.json(JSON.parse(stdout.trim()));
  } catch (err: any) {
    res.json({
      status: "degraded",
      server: "Enterprise AI Toolkit MCP",
      version: "0.1.0",
      error: err.message,
    });
  }
});

app.get("/api/mcp/tools", async (req, res) => {
  const rpcReq = { jsonrpc: "2.0", id: Date.now(), method: "tools/list" };
  const rpcResp = await runPythonMcp(rpcReq);
  if (rpcResp.result) {
    res.json(rpcResp.result.tools || []);
  } else {
    res.status(500).json({ error: rpcResp.error || "Failed to list tools" });
  }
});

app.post("/api/mcp/call", async (req, res) => {
  const { tool, arguments: args } = req.body;
  const rpcReq = {
    jsonrpc: "2.0",
    id: Date.now(),
    method: "tools/call",
    params: { name: tool, arguments: args || {} },
  };
  const rpcResp = await runPythonMcp(rpcReq);
  if (rpcResp.result) {
    const textContent = rpcResp.result.content?.[0]?.text;
    try {
      res.json({
        success: !rpcResp.result.isError,
        data: JSON.parse(textContent),
      });
    } catch {
      res.json({
        success: !rpcResp.result.isError,
        data: textContent,
      });
    }
  } else {
    res.status(500).json({ error: rpcResp.error || "Tool call failed" });
  }
});

app.get("/api/mcp/resources", async (req, res) => {
  const uri = (req.query.uri as string) || "resource://enterprise-ai/catalog";
  const rpcReq = {
    jsonrpc: "2.0",
    id: Date.now(),
    method: "resources/read",
    params: { uri },
  };
  const rpcResp = await runPythonMcp(rpcReq);
  if (rpcResp.result?.contents?.[0]?.text) {
    res.json(JSON.parse(rpcResp.result.contents[0].text));
  } else {
    res.status(404).json({ error: "Resource not found" });
  }
});

app.get("/api/mcp/prompts", async (req, res) => {
  const rpcReq = { jsonrpc: "2.0", id: Date.now(), method: "prompts/list" };
  const rpcResp = await runPythonMcp(rpcReq);
  res.json(rpcResp.result?.prompts || []);
});

app.post("/api/mcp/demo-workflow", async (req, res) => {
  try {
    const { stdout } = await execAsync(
      "python3 -c 'from enterprise_ai_mcp.cli import run_e2e_demo; run_e2e_demo()'",
      { cwd: process.cwd() }
    );
    res.json({
      success: true,
      log_output: stdout,
      steps_completed: 6,
      timestamp: new Date().toISOString(),
    });
  } catch (err: any) {
    res.status(500).json({ success: false, error: err.message });
  }
});

// Vite / Static Middleware
async function startServer() {
  if (process.env.NODE_ENV !== "production") {
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: "spa",
    });
    app.use(vite.middlewares);
  } else {
    const distPath = path.join(process.cwd(), "dist");
    app.use(express.static(distPath));
    app.get("*", (req, res) => {
      res.sendFile(path.join(distPath, "index.html"));
    });
  }

  app.listen(PORT, "0.0.0.0", () => {
    console.log(`Server running on http://localhost:${PORT}`);
  });
}

startServer();
