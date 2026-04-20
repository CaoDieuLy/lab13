from __future__ import annotations

import contextlib
import os
from typing import Any

from dotenv import load_dotenv

# Nap .env som de Langfuse client doc duoc key ngay khi import module.
load_dotenv()

try:
    from langfuse import get_client, observe, propagate_attributes
    langfuse_context = get_client()
except Exception:  # pragma: no cover
    def observe(*args: Any, **kwargs: Any):
        def decorator(func):
            return func
        return decorator

    def propagate_attributes(*args: Any, **kwargs: Any):
        return contextlib.nullcontext()

    class _DummyContext:
        def update_current_generation(self, **kwargs: Any) -> None:
            return None

    langfuse_context = _DummyContext()


def tracing_enabled() -> bool:
    return bool(os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY"))
