from __future__ import annotations

from collections import Counter
from statistics import mean
import time

REQUEST_LATENCIES: list[int] = []
REQUEST_COSTS: list[float] = []
REQUEST_TOKENS_IN: list[int] = []
REQUEST_TOKENS_OUT: list[int] = []
ERRORS: Counter[str] = Counter()
TRAFFIC: int = 0
QUALITY_SCORES: list[float] = []
SERIES: list[dict] = []
MAX_SERIES_POINTS = 4000


def record_request(latency_ms: int, cost_usd: float, tokens_in: int, tokens_out: int, quality_score: float) -> None:
    global TRAFFIC
    TRAFFIC += 1
    REQUEST_LATENCIES.append(latency_ms)
    REQUEST_COSTS.append(cost_usd)
    REQUEST_TOKENS_IN.append(tokens_in)
    REQUEST_TOKENS_OUT.append(tokens_out)
    QUALITY_SCORES.append(quality_score)
    _append_series_point()



def record_error(error_type: str) -> None:
    ERRORS[error_type] += 1
    _append_series_point()



def percentile(values: list[int], p: int) -> float:
    if not values:
        return 0.0
    items = sorted(values)
    idx = max(0, min(len(items) - 1, round((p / 100) * len(items) + 0.5) - 1))
    return float(items[idx])



def snapshot() -> dict:
    return {
        "traffic": TRAFFIC,
        "latency_p50": percentile(REQUEST_LATENCIES, 50),
        "latency_p95": percentile(REQUEST_LATENCIES, 95),
        "latency_p99": percentile(REQUEST_LATENCIES, 99),
        "avg_cost_usd": round(mean(REQUEST_COSTS), 4) if REQUEST_COSTS else 0.0,
        "total_cost_usd": round(sum(REQUEST_COSTS), 4),
        "tokens_in_total": sum(REQUEST_TOKENS_IN),
        "tokens_out_total": sum(REQUEST_TOKENS_OUT),
        "error_breakdown": dict(ERRORS),
        "quality_avg": round(mean(QUALITY_SCORES), 4) if QUALITY_SCORES else 0.0,
    }


def _append_series_point() -> None:
    now_ms = int(time.time() * 1000)
    point = {"ts_ms": now_ms, **snapshot()}
    SERIES.append(point)
    if len(SERIES) > MAX_SERIES_POINTS:
        del SERIES[: len(SERIES) - MAX_SERIES_POINTS]


def history(window_seconds: int = 3600, max_points: int = 180) -> list[dict]:
    if window_seconds <= 0:
        window_seconds = 3600
    if max_points <= 0:
        max_points = 180

    if not SERIES:
        _append_series_point()

    cutoff_ms = int(time.time() * 1000) - window_seconds * 1000
    points = [p for p in SERIES if int(p.get("ts_ms", 0)) >= cutoff_ms]
    if not points:
        points = SERIES[-1:]

    if len(points) > max_points:
        step = max(1, len(points) // max_points)
        sampled = points[::step]
        if sampled[-1] is not points[-1]:
            sampled.append(points[-1])
        points = sampled

    return points
