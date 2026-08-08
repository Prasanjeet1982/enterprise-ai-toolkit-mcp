"""
Tracing context for request ID generation and trace tracking.
"""

import uuid
from contextvars import ContextVar
from typing import Optional

_request_id_ctx_var: ContextVar[Optional[str]] = ContextVar("request_id", default=None)


def set_request_id(request_id: Optional[str] = None) -> str:
    req_id = request_id or f"req-{uuid.uuid4().hex[:12]}"
    _request_id_ctx_var.set(req_id)
    return req_id


def get_request_id() -> str:
    req_id = _request_id_ctx_var.get()
    if not req_id:
        return set_request_id()
    return req_id
