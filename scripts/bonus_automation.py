from __future__ import annotations

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import httpx

QUERIES_PATH = Path("data/sample_queries.jsonl")
OUTPUT_PATH = Path("data/bonus_report.json")


def load_queries() -> list[dict]:
    return [json.loads(line) for line in QUERIES_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]


def fetch_metrics(client: httpx.Client, base_url: str) -> dict:
    return client.get(f"{base_url}/metrics", timeout=20.0).json()


def counter_delta(after: dict, before: dict) -> dict:
    keys = set(before.keys()) | set(after.keys())
    return {k: int(after.get(k, 0)) - int(before.get(k, 0)) for k in keys}


def metrics_delta(after: dict, before: dict) -> dict:
    traffic_delta = int(after["traffic"]) - int(before["traffic"])
    cost_delta = float(after["total_cost_usd"]) - float(before["total_cost_usd"])
    tokens_in_delta = int(after["tokens_in_total"]) - int(before["tokens_in_total"])
    tokens_out_delta = int(after["tokens_out_total"]) - int(before["tokens_out_total"])
    errors_delta = counter_delta(after.get("error_breakdown", {}), before.get("error_breakdown", {}))
    error_count_delta = sum(v for v in errors_delta.values() if v > 0)

    avg_cost_per_request = (cost_delta / traffic_delta) if traffic_delta > 0 else 0.0
    error_rate_pct = (error_count_delta / traffic_delta * 100) if traffic_delta > 0 else 0.0

    return {
        "traffic": traffic_delta,
        "total_cost_usd": round(cost_delta, 6),
        "avg_cost_per_request_usd": round(avg_cost_per_request, 6),
        "tokens_in_total": tokens_in_delta,
        "tokens_out_total": tokens_out_delta,
        "error_count": error_count_delta,
        "error_rate_pct": round(error_rate_pct, 4),
        "latency_p95_ms": float(after["latency_p95"]),
        "latency_p99_ms": float(after["latency_p99"]),
    }


def send_workload(client: httpx.Client, base_url: str, queries: list[dict], rounds: int) -> None:
    for _ in range(rounds):
        for payload in queries:
            client.post(f"{base_url}/chat", json=payload, timeout=30.0)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run bonus automation for cost optimization evidence.")
    parser.add_argument("--base-url", default="http://127.0.0.1:8000", help="Target app base URL.")
    parser.add_argument("--rounds", type=int, default=2, help="How many times to replay sample queries.")
    parser.add_argument("--output", default=str(OUTPUT_PATH), help="Output JSON report path.")
    args = parser.parse_args()

    base_url = args.base_url.rstrip("/")
    output_path = Path(args.output)
    queries = load_queries()

    with httpx.Client(timeout=30.0) as client:
        # Baseline run (optimization OFF)
        client.post(f"{base_url}/optimization/disable", timeout=20.0)
        baseline_before = fetch_metrics(client, base_url)
        started_baseline = time.perf_counter()
        send_workload(client, base_url, queries, rounds=args.rounds)
        baseline_duration_s = time.perf_counter() - started_baseline
        baseline_after = fetch_metrics(client, base_url)
        baseline_stats = metrics_delta(baseline_after, baseline_before)
        baseline_stats["duration_s"] = round(baseline_duration_s, 3)

        # Optimized run (optimization ON)
        client.post(f"{base_url}/optimization/enable", timeout=20.0)
        optimized_before = fetch_metrics(client, base_url)
        started_optimized = time.perf_counter()
        send_workload(client, base_url, queries, rounds=args.rounds)
        optimized_duration_s = time.perf_counter() - started_optimized
        optimized_after = fetch_metrics(client, base_url)
        optimized_stats = metrics_delta(optimized_after, optimized_before)
        optimized_stats["duration_s"] = round(optimized_duration_s, 3)

    baseline_avg = baseline_stats["avg_cost_per_request_usd"]
    optimized_avg = optimized_stats["avg_cost_per_request_usd"]
    savings_pct = ((baseline_avg - optimized_avg) / baseline_avg * 100.0) if baseline_avg > 0 else 0.0

    report = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "base_url": base_url,
        "rounds": args.rounds,
        "workload_requests": len(queries) * args.rounds,
        "baseline": baseline_stats,
        "optimized": optimized_stats,
        "cost_reduction_pct": round(savings_pct, 2),
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print("Bonus automation completed.")
    print(f"- Report: {output_path}")
    print(f"- Baseline avg cost/request: ${baseline_avg:.6f}")
    print(f"- Optimized avg cost/request: ${optimized_avg:.6f}")
    print(f"- Cost reduction: {report['cost_reduction_pct']:.2f}%")


if __name__ == "__main__":
    main()
