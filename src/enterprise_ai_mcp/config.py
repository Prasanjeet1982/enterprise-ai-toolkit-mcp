"""
Configuration settings for Enterprise AI Toolkit MCP.
Reads environment variables with Pydantic / dataclass settings and sensible defaults.
"""

import os
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Settings:
    environment: str = field(
        default_factory=lambda: os.getenv("ENVIRONMENT", "development")
    )
    log_level: str = field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))
    mcp_host: str = field(default_factory=lambda: os.getenv("MCP_HOST", "0.0.0.0"))
    mcp_port: int = field(
        default_factory=lambda: int(os.getenv("MCP_PORT", "8000"))
    )

    # API Keys & LLM Config
    llm_provider: str = field(
        default_factory=lambda: os.getenv("LLM_PROVIDER", "mock").lower()
    )
    gemini_api_key: Optional[str] = field(
        default_factory=lambda: os.getenv("GEMINI_API_KEY")
    )
    openai_api_key: Optional[str] = field(
        default_factory=lambda: os.getenv("OPENAI_API_KEY")
    )

    # Vector & Graph Config
    vector_store_type: str = field(
        default_factory=lambda: os.getenv("VECTOR_STORE", "memory")
    )
    neo4j_uri: Optional[str] = field(default_factory=lambda: os.getenv("NEO4J_URI"))
    neo4j_username: Optional[str] = field(
        default_factory=lambda: os.getenv("NEO4J_USERNAME")
    )
    neo4j_password: Optional[str] = field(
        default_factory=lambda: os.getenv("NEO4J_PASSWORD")
    )

    # Database
    database_url: str = field(
        default_factory=lambda: os.getenv("DATABASE_URL", "sqlite:///./bfsi_demo.db")
    )

    # Security
    api_key: str = field(
        default_factory=lambda: os.getenv("API_KEY", "enterprise-mcp-secret-key")
    )
    enable_audit_log: bool = field(
        default_factory=lambda: os.getenv("ENABLE_AUDIT_LOG", "true").lower() == "true"
    )

    def is_demo_mode(self) -> bool:
        """Returns True if no external API keys are configured or provider is set to mock."""
        return self.llm_provider == "mock" or (
            not self.gemini_api_key and not self.openai_api_key
        )


settings = Settings()
