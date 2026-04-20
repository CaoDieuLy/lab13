from __future__ import annotations

import time
import uuid

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from structlog.contextvars import bind_contextvars, clear_contextvars


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Xoa context cu de tranh ro ri du lieu giua cac request.
        clear_contextvars()

        # Uu tien x-request-id tu client; neu khong co thi tao moi.
        incoming_request_id = request.headers.get("x-request-id")
        correlation_id = incoming_request_id or f"req-{uuid.uuid4().hex[:8]}"
        
        # Bind correlation_id vao context de moi log dong bo theo request.
        bind_contextvars(correlation_id=correlation_id)
        
        request.state.correlation_id = correlation_id
        
        start = time.perf_counter()
        response = await call_next(request)
        
        elapsed_ms = int((time.perf_counter() - start) * 1000)
        response.headers["x-request-id"] = correlation_id
        response.headers["x-response-time-ms"] = str(elapsed_ms)
        
        return response
