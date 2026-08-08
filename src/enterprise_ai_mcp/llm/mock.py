"""
Mock LLM Provider for offline demo mode without API keys.
Returns realistic structured JSON and text based on context.
"""

import json
import re
from typing import Dict, Any, Optional
from .base import LLMProvider, LLMResponse


class MockLLMProvider(LLMProvider):
    def __init__(self, model_name: str = "mock-enterprise-llm"):
        self.model_name = model_name

    def generate_text(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 1000,
    ) -> LLMResponse:
        prompt_lower = prompt.lower()
        if "contract" in prompt_lower:
            text = (
                "Based on the contract analysis, the agreement is between Acme Corp and TechSupply Inc. "
                "The contract duration is 24 months with an annual value of $250,000. Key risks include "
                "unlimited liability in clause 12.4 and an automatic 60-day renewal notice period."
            )
        elif "rag" in prompt_lower or "question" in prompt_lower:
            text = (
                "According to the provided internal documents, the compliance requirement for enterprise "
                "data retention mandates a 7-year storage period for customer transaction logs with AES-256 "
                "encryption at rest. Multi-factor authentication must be enforced across all privileged access endpoints."
            )
        elif "sql" in prompt_lower:
            text = "SELECT customer_id, first_name, last_name, SUM(amount) as total_spent FROM transactions JOIN customers ON customers.id = transactions.customer_id GROUP BY customer_id ORDER BY total_spent DESC LIMIT 10;"
        else:
            text = (
                f"[Enterprise AI Response - Demo Mode]\nProcessed request: {prompt[:120]}...\n"
                "The AI solution was designed with zero-trust security, distributed vector index, and serverless compute."
            )

        p_tokens = len(prompt.split())
        c_tokens = len(text.split())
        return LLMResponse(
            content=text,
            model=self.model_name,
            prompt_tokens=p_tokens,
            completion_tokens=c_tokens,
            total_tokens=p_tokens + c_tokens,
            estimated_cost_usd=round((p_tokens * 0.00000015) + (c_tokens * 0.0000006), 6),
        )

    def generate_json(
        self,
        prompt: str,
        system_instruction: Optional[str] = None,
        temperature: float = 0.2,
    ) -> Dict[str, Any]:
        prompt_lower = prompt.lower()
        if "contract" in prompt_lower:
            return {
                "contract_summary": "Commercial SaaS and Services Agreement with 24-month term.",
                "parties": ["Acme Financial Services", "Global Cloud Solutions Ltd"],
                "key_dates": [
                    {"event": "Effective Date", "date": "2025-01-01"},
                    {"event": "Expiration Date", "date": "2027-01-01"},
                    {"event": "Renewal Notice Deadline", "date": "2026-11-01"},
                ],
                "financial_terms": [
                    {"description": "Annual Platform Fee", "amount": 180000.0, "currency": "USD"},
                    {"description": "Implementation Support", "amount": 25000.0, "currency": "USD"},
                ],
                "obligations": [
                    "Maintain 99.95% uptime SLA",
                    "Conduct annual SOC2 Type II audit",
                    "Notify customer of data breaches within 24 hours",
                ],
                "risks": [
                    "Uncapped indemnification liability for IP infringement",
                    "Auto-renewal unless terminated 60 days prior",
                ],
                "missing_information": ["Disaster recovery RTO/RPO targets not specified"],
                "risk_score": 68,
            }

        if "architecture" in prompt_lower:
            return {
                "solution_name": "Enterprise Agentic Document Intelligence Platform",
                "recommended_llm": "gemini-2.5-flash",
                "embedding_model": "text-embedding-004",
                "vector_database": "Vertex AI Vector Search / PgVector",
                "orchestration": "FastMCP Server + LangChain/LlamaIndex",
                "storage": "Google Cloud Storage / PostgreSQL",
                "security_controls": [
                    "OAuth2 / OIDC Authentication",
                    "Role-Based Access Control (RBAC)",
                    "Data encryption at rest (KMS) & in transit (TLS 1.3)",
                    "Prompt Guard & SQL Injection Validator",
                ],
                "observability": ["OpenTelemetry tracing", "Structured JSON audit logging", "Prometheus metrics"],
                "estimated_monthly_cost_usd": 1250.0,
                "scalability_notes": "Stateless Cloud Run container setup with autoscaling up to 100 instances.",
            }

        return {
            "status": "success",
            "mode": "demo",
            "extracted_info": "Sample structured response for enterprise AI pipeline.",
            "data": {"processed_prompt_length": len(prompt)},
        }
