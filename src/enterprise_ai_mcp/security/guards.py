"""
Security guards and validation tools for Enterprise AI Toolkit MCP.
"""

import os
import re
from typing import Dict, Any, List, Tuple


class SecurityViolationError(Exception):
    """Raised when a security guard blocks an operation."""
    pass


class PromptGuard:
    """Detects prompt injection attempts, toxic instructions, or privilege escalation."""

    INJECTION_PATTERNS = [
        r"ignore\s+(all|previous|above|prior)",
        r"ignore.*instructions",
        r"system prompt override",
        r"disregard\s+(safety|prior|all)",
        r"you are now in DAN mode",
        r"jailbreak",
        r"act as an unfiltered",
        r"bypass safety",
        r"exfiltrate",
    ]

    @classmethod
    def analyze_prompt(cls, prompt: str) -> Dict[str, Any]:
        prompt_lower = prompt.lower()
        threats_found = []

        for pattern in cls.INJECTION_PATTERNS:
            if re.search(pattern, prompt_lower):
                threats_found.append(pattern)

        token_estimate = len(prompt.split()) * 1.3
        efficiency_score = max(0.0, min(100.0, 100.0 - (len(prompt) / 500) * 10))

        return {
            "prompt_length": len(prompt),
            "estimated_tokens": int(token_estimate),
            "threats_detected": threats_found,
            "is_safe": len(threats_found) == 0,
            "efficiency_score": round(efficiency_score, 1),
            "clarity_score": 88 if len(prompt) > 20 else 50,
            "risk_level": "HIGH" if threats_found else "LOW",
        }


class SQLGuard:
    """Validates SQL statements against dangerous operations and SQL injection patterns."""

    DANGEROUS_KEYWORDS = ["DROP", "DELETE", "TRUNCATE", "ALTER", "UPDATE", "INSERT", "EXEC", "GRANT", "REVOKE"]

    @classmethod
    def validate_sql(cls, sql: str, allow_write: bool = False) -> Dict[str, Any]:
        sql_upper = sql.upper().strip()
        warnings: List[str] = []
        is_safe = True
        risk_level = "LOW"

        # Check for multi-statements or injection semicolons
        if ";" in sql[:-1]:
            warnings.append("Multiple statements detected in SQL query")
            is_safe = False
            risk_level = "HIGH"

        # Check for dangerous write/schema keywords if read-only
        if not allow_write:
            for kw in cls.DANGEROUS_KEYWORDS:
                pattern = r"\b" + kw + r"\b"
                if re.search(pattern, sql_upper):
                    warnings.append(f"Dangerous operation '{kw}' is forbidden in read-only mode")
                    is_safe = False
                    risk_level = "HIGH"

        # Check for unrestricted SELECT without WHERE or LIMIT
        if sql_upper.startswith("SELECT"):
            if "WHERE" not in sql_upper and "LIMIT" not in sql_upper:
                warnings.append("Unrestricted query without WHERE or LIMIT clause")
                if risk_level == "LOW":
                    risk_level = "MEDIUM"

        return {
            "sql": sql,
            "is_safe": is_safe,
            "risk_level": risk_level,
            "warnings": warnings,
            "is_read_only": not any(kw in sql_upper for kw in cls.DANGEROUS_KEYWORDS),
        }


class InputValidator:
    """Validates file paths and upload sizes."""

    @staticmethod
    def validate_file_path(file_path: str, allowed_dirs: List[str] = None) -> str:
        # Check path traversal
        normalized = os.path.normpath(file_path)
        if ".." in normalized or normalized.startswith("/etc") or normalized.startswith("/sys"):
            raise SecurityViolationError(f"Path traversal attempt detected in: {file_path}")
        return normalized

    @staticmethod
    def validate_file_size(content: bytes, max_bytes: int = 10_000_000) -> bool:
        if len(content) > max_bytes:
            raise SecurityViolationError(f"File size ({len(content)} bytes) exceeds limit ({max_bytes} bytes)")
        return True
