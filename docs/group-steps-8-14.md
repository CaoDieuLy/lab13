# Group Execution Guide (Steps 8-14)

This file tracks only group-level completion.  
Do not fill individual member contribution sections here.

## Step 8 - Validate logs

Command:

```bash
python scripts/validate_logs.py
```

Target:

- `Basic JSON schema` = PASSED
- `Correlation ID propagation` = PASSED
- `Log enrichment` = PASSED
- `PII scrubbing` = PASSED
- Estimated score >= 80 (current target: 100/100)

## Step 9 - Manual log review

Open `data/logs.jsonl`, confirm:

- `request_received` includes `correlation_id`, `user_id_hash`, `session_id`, `feature`, `model`, `env`
- PII is redacted (`[REDACTED_EMAIL]`, `[REDACTED_CREDIT_CARD]`, etc.)

Capture:

- `docs/evidence/03-logs-correlation-id.png`
- `docs/evidence/04-logs-pii-redaction.png`

## Step 10 - Langfuse trace check

After load test:

```bash
python scripts/load_test.py --concurrency 5
```

Confirm in Langfuse:

- At least 10 traces in list
- One trace waterfall opens successfully
- Metadata/tags include expected context (feature/model and request context)

Capture:

- `docs/evidence/01-langfuse-trace-list.png`
- `docs/evidence/02-langfuse-trace-waterfall.png`

## Step 11 - Metrics snapshot

Command:

```bash
python -c "import httpx, json; print(json.dumps(httpx.get('http://127.0.0.1:8000/metrics').json(), indent=2))"
```

Required fields for dashboard:

- `traffic`
- `latency_p50`, `latency_p95`, `latency_p99`
- `error_breakdown`
- `avg_cost_usd`, `total_cost_usd`
- `tokens_in_total`, `tokens_out_total`
- `quality_avg`

## Step 12 - Dashboard (implemented in app)

Open:

```text
http://127.0.0.1:8000/dashboard
```

Must include 6 panels:

1. Latency P50/P95/P99
2. Traffic
3. Error rate or error breakdown
4. Cost over time
5. Tokens in/out
6. Quality proxy

Quality constraints:

- default range = 1h
- auto-refresh = 15-30s
- has threshold/SLO line
- unit labels are clear

Capture:

- `docs/evidence/05-dashboard-6-panels.png`

## Step 13 - Alerts + SLO

Verify files:

- `config/slo.yaml`
- `config/alert_rules.yaml`
- `docs/alerts.md`

Need at least 3 alerts:

- `high_latency_p95`
- `high_error_rate`
- `cost_budget_spike`

Capture:

- `docs/evidence/06-alert-rules-runbook.png`

## Step 14 - Incident response (`rag_slow`)

Commands:

```bash
python scripts/inject_incident.py --scenario rag_slow
python scripts/load_test.py --concurrency 5
python scripts/inject_incident.py --scenario rag_slow --disable
```

Record in report:

- symptom (P95 rises)
- root cause (slow retrieval/RAG span)
- proof (trace ID or log line)
- fix action
- preventive measure

Optional capture:

- `docs/evidence/07-incident-before-after.png`

## Bonus execution (all 4 items)

1. Cost optimization (+3):
   - Run:
   ```bash
   python scripts/bonus_automation.py --rounds 2
   ```
   - Use `data/bonus_report.json` as before/after evidence.

2. Dashboard quality (+3):
   - Use built-in `/dashboard` with live SLO summary, controls, and 6 required panels.
   - Capture polished full-page screenshot.

3. Automation (+2):
   - `scripts/bonus_automation.py` is a one-command workflow for baseline/optimized comparison.
   - Capture terminal output and saved report path.

4. Audit logs (+2):
   - Verify `data/audit.jsonl` contains events:
     - `chat_request_received`
     - `chat_response_sent`
     - `incident_enabled` / `incident_disabled`
     - `cost_optimization_enabled` / `cost_optimization_disabled`
   - Capture one screenshot proving separated audit stream.
