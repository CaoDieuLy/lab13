from __future__ import annotations

import os

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from structlog.contextvars import bind_contextvars

from .agent import LabAgent
from .audit import write_audit_event
from .dashboard import render_dashboard_html
from .incidents import disable, enable, status
from .logging_config import configure_logging, get_logger
from .metrics import history, record_error, snapshot
from .middleware import CorrelationIdMiddleware
from .pii import hash_user_id, summarize_text
from .schemas import ChatRequest, ChatResponse
from .tracing import propagate_attributes, tracing_enabled

configure_logging()
log = get_logger()
app = FastAPI(title="Day 13 Observability Lab")
app.add_middleware(CorrelationIdMiddleware)
agent = LabAgent()


@app.on_event("startup")
async def startup() -> None:
    tracing_flag = tracing_enabled()
    log.info(
        "app_started",
        service=os.getenv("APP_NAME", "day13-observability-lab"),
        env=os.getenv("APP_ENV", "dev"),
        payload={"tracing_enabled": tracing_flag},
    )
    write_audit_event(
        "app_started",
        "ok",
        details={"env": os.getenv("APP_ENV", "dev"), "tracing_enabled": tracing_flag},
    )


@app.get("/health")
async def health() -> dict:
    return {"ok": True, "tracing_enabled": tracing_enabled(), "incidents": status()}


@app.get("/metrics")
async def metrics() -> dict:
    return snapshot()


@app.get("/metrics/history")
async def metrics_history(window_seconds: int = 3600, max_points: int = 180) -> dict:
    return {
        "window_seconds": window_seconds,
        "max_points": max_points,
        "current": snapshot(),
        "points": history(window_seconds=window_seconds, max_points=max_points),
    }


@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard() -> HTMLResponse:
    return HTMLResponse(content=render_dashboard_html())


@app.post("/chat", response_model=ChatResponse)
async def chat(request: Request, body: ChatRequest) -> ChatResponse:
    selected_model = agent.selected_model_for(body.feature, body.message)

    # Gan context theo request de toan bo log API co du metadata can thiet.
    bind_contextvars(
        user_id_hash=hash_user_id(body.user_id),
        session_id=body.session_id,
        feature=body.feature,
        model=selected_model,
        env=os.getenv("APP_ENV", "dev"),
    )
    correlation_id = request.state.correlation_id
    actor = hash_user_id(body.user_id)

    log.info(
        "request_received",
        service="api",
        payload={"message_preview": summarize_text(body.message)},
    )
    write_audit_event(
        "chat_request_received",
        "ok",
        correlation_id=correlation_id,
        actor=actor,
        details={
            "feature": body.feature,
            "session_id": body.session_id,
            "model": selected_model,
            "message_preview": summarize_text(body.message),
        },
    )
    try:
        # Langfuse v4 can bo sung trace attributes qua propagate_attributes.
        with propagate_attributes(
            user_id=actor,
            session_id=body.session_id,
            tags=["lab", body.feature, selected_model],
            trace_name="run",
        ):
            result = agent.run(
                user_id=body.user_id,
                feature=body.feature,
                session_id=body.session_id,
                message=body.message,
                selected_model=selected_model,
            )
        log.info(
            "response_sent",
            service="api",
            model=result.model,
            latency_ms=result.latency_ms,
            tokens_in=result.tokens_in,
            tokens_out=result.tokens_out,
            cost_usd=result.cost_usd,
            payload={"answer_preview": summarize_text(result.answer)},
        )
        write_audit_event(
            "chat_response_sent",
            "ok",
            correlation_id=correlation_id,
            actor=actor,
            details={
                "feature": body.feature,
                "model": result.model,
                "latency_ms": result.latency_ms,
                "tokens_in": result.tokens_in,
                "tokens_out": result.tokens_out,
                "cost_usd": result.cost_usd,
            },
        )
        return ChatResponse(
            answer=result.answer,
            correlation_id=correlation_id,
            latency_ms=result.latency_ms,
            tokens_in=result.tokens_in,
            tokens_out=result.tokens_out,
            cost_usd=result.cost_usd,
            quality_score=result.quality_score,
        )
    except Exception as exc:  # pragma: no cover
        error_type = type(exc).__name__
        record_error(error_type)
        log.error(
            "request_failed",
            service="api",
            error_type=error_type,
            payload={"detail": str(exc), "message_preview": summarize_text(body.message)},
        )
        write_audit_event(
            "chat_request_failed",
            "error",
            correlation_id=correlation_id,
            actor=actor,
            details={"error_type": error_type, "model": selected_model},
        )
        raise HTTPException(status_code=500, detail=error_type) from exc


@app.get("/optimization")
async def optimization_status() -> dict:
    return {
        "enabled": agent.cost_optimization_enabled,
        "default_model": agent.model,
        "optimized_model": agent.optimized_model,
    }


@app.post("/optimization/enable")
async def enable_optimization(request: Request) -> JSONResponse:
    agent.set_cost_optimization(True)
    correlation_id = request.state.correlation_id
    log.warning(
        "cost_optimization_enabled",
        service="control",
        payload={"enabled": True, "optimized_model": agent.optimized_model},
    )
    write_audit_event(
        "cost_optimization_enabled",
        "ok",
        correlation_id=correlation_id,
        details={"enabled": True, "optimized_model": agent.optimized_model},
    )
    return JSONResponse(
        {
            "ok": True,
            "optimization": {
                "enabled": agent.cost_optimization_enabled,
                "default_model": agent.model,
                "optimized_model": agent.optimized_model,
            },
        }
    )


@app.post("/optimization/disable")
async def disable_optimization(request: Request) -> JSONResponse:
    agent.set_cost_optimization(False)
    correlation_id = request.state.correlation_id
    log.warning("cost_optimization_disabled", service="control", payload={"enabled": False})
    write_audit_event(
        "cost_optimization_disabled",
        "ok",
        correlation_id=correlation_id,
        details={"enabled": False},
    )
    return JSONResponse(
        {
            "ok": True,
            "optimization": {
                "enabled": agent.cost_optimization_enabled,
                "default_model": agent.model,
                "optimized_model": agent.optimized_model,
            },
        }
    )


@app.post("/incidents/{name}/enable")
async def enable_incident(name: str, request: Request) -> JSONResponse:
    try:
        enable(name)
        correlation_id = request.state.correlation_id
        log.warning("incident_enabled", service="control", payload={"name": name})
        write_audit_event(
            "incident_enabled",
            "ok",
            correlation_id=correlation_id,
            details={"name": name},
        )
        return JSONResponse({"ok": True, "incidents": status()})
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.post("/incidents/{name}/disable")
async def disable_incident(name: str, request: Request) -> JSONResponse:
    try:
        disable(name)
        correlation_id = request.state.correlation_id
        log.warning("incident_disabled", service="control", payload={"name": name})
        write_audit_event(
            "incident_disabled",
            "ok",
            correlation_id=correlation_id,
            details={"name": name},
        )
        return JSONResponse({"ok": True, "incidents": status()})
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
