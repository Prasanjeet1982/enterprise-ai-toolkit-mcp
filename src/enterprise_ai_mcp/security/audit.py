"""
Authentication and Audit logging for security compliance.
"""

import time
from typing import Dict, Any, Optional
from ..config import settings
from ..observability import logger


def authenticate_api_key(api_key: Optional[str]) -> bool:
    """Verifies API key if configured."""
    if not settings.api_key:
        return True
    return api_key == settings.api_key


class AuditLogger:
    @staticmethod
    def log_event(event_type: str, user_id: str, details: Dict[str, Any], status: str = "SUCCESS"):
        if settings.enable_audit_log:
            logger.info(
                f"AUDIT_EVENT: [{event_type}] user={user_id} status={status}",
                extra={
                    "extra": {
                        "audit": True,
                        "event_type": event_type,
                        "user_id": user_id,
                        "details": details,
                        "status": status,
                        "timestamp": time.time(),
                    }
                },
            )
