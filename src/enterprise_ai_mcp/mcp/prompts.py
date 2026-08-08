"""
MCP Prompts provider.
Exposes standard enterprise prompts:
- enterprise_rag_analysis
- enterprise_contract_review
- enterprise_sql_analysis
- enterprise_ai_architecture
"""

from typing import Dict, Any, List, Optional


class MCPPromptManager:
    PROMPTS = {
        "enterprise_rag_analysis": {
            "name": "enterprise_rag_analysis",
            "description": "Guides the agent through grounded RAG document research with citation requirements.",
            "arguments": [
                {"name": "question", "description": "The user inquiry to research", "required": True},
                {"name": "domain", "description": "BFSI, Healthcare, or Legal", "required": False},
            ],
            "template": (
                "You are an Enterprise Knowledge Assistant. Use the 'search_knowledge' and 'generate_rag_answer' tools "
                "to answer the question: '{question}'. Verify all statements against retrieved sources and provide citations."
            ),
        },
        "enterprise_contract_review": {
            "name": "enterprise_contract_review",
            "description": "Instructs the agent to extract and audit legal contract risks.",
            "arguments": [
                {"name": "contract_text", "description": "Text content of the contract to review", "required": True}
            ],
            "template": (
                "You are an Enterprise Legal AI. Use the 'analyze_contract' tool on the provided contract text. "
                "Highlight key liability risks, financial terms, and missing compliance clauses."
            ),
        },
        "enterprise_sql_analysis": {
            "name": "enterprise_sql_analysis",
            "description": "Guides natural language SQL query generation, safety validation, and execution.",
            "arguments": [
                {"name": "natural_question", "description": "Business query to answer from SQL database", "required": True}
            ],
            "template": (
                "First call 'analyze_database_schema' to review available tables. Next, call 'generate_sql' for question '{natural_question}'. "
                "Then validate the query using 'validate_sql'. If safe, execute it with 'execute_sql' and summarize findings."
            ),
        },
        "enterprise_ai_architecture": {
            "name": "enterprise_ai_architecture",
            "description": "Generates complete end-to-end cloud GenAI architecture proposal.",
            "arguments": [
                {"name": "business_problem", "description": "The problem statement", "required": True},
                {"name": "expected_volume", "description": "Expected document or request volume", "required": False},
            ],
            "template": (
                "Use the 'design_ai_architecture' and 'estimate_ai_solution_cost' tools for problem: '{business_problem}'. "
                "Return a structured solution proposal with tech stack, cost estimation, and Mermaid architecture diagram."
            ),
        },
    }

    @classmethod
    def list_prompts(cls) -> List[Dict[str, Any]]:
        return [
            {
                "name": p["name"],
                "description": p["description"],
                "arguments": p["arguments"],
            }
            for p in cls.PROMPTS.values()
        ]

    @classmethod
    def get_prompt(cls, prompt_name: str, args: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        p = cls.PROMPTS.get(prompt_name)
        if not p:
            return {"error": f"Prompt '{prompt_name}' not found."}

        args = args or {}
        template = p["template"]

        # Format template
        for arg_def in p["arguments"]:
            val = args.get(arg_def["name"], f"[{arg_def['name']}]")
            template = template.replace(f"{{{arg_def['name']}}}", str(val))

        return {
            "name": p["name"],
            "description": p["description"],
            "messages": [
                {
                    "role": "user",
                    "content": template,
                }
            ],
        }


mcp_prompt_manager = MCPPromptManager()
