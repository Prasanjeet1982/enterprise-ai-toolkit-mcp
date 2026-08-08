"""
Security unit tests for path traversal, SQL injection, and audit logging.
"""

import pytest
from enterprise_ai_mcp.security import PromptGuard, SQLGuard, InputValidator, SecurityViolationError, AuditLogger


def test_path_traversal_blocked():
    with pytest.raises(SecurityViolationError):
        InputValidator.validate_file_path("../../etc/passwd")


def test_sql_injection_blocked():
    res = SQLGuard.validate_sql("SELECT * FROM users; DROP TABLE users;")
    assert res["is_safe"] is False


def test_audit_logger():
    AuditLogger.log_event("TEST_EVENT", "user-123", {"action": "test_run"})
