# Deployment Guide

## Local Installation

```bash
# Clone repository
git clone https://github.com/enterprise/enterprise-ai-toolkit-mcp.git
cd enterprise-ai-toolkit-mcp

# Install in editable mode
pip install -e .

# Run CLI
enterprise-ai-mcp list-tools
enterprise-ai-mcp demo
```

## Running via Docker

```bash
# Build image
docker build -t enterprise-ai-mcp .

# Run container
docker run -p 8000:8000 enterprise-ai-mcp
```

## Running via Docker Compose

```bash
docker-compose up -d
```

## Connecting to Claude Desktop / MCP Clients

Add the following to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "enterprise-ai": {
      "command": "enterprise-ai-mcp",
      "args": ["server"],
      "env": {
        "LLM_PROVIDER": "mock",
        "LOG_LEVEL": "INFO"
      }
    }
  }
}
```
