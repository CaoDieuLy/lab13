# Day 13 Lab Gap Checklist (Group + Individual)

Last audit date: 2026-04-20

## 1) Current status (what is already done)

- [x] Core TODOs in code are completed:
  - `app/middleware.py` correlation id propagation
  - `app/logging_config.py` PII scrub processor in logging pipeline
  - `app/main.py` log enrichment context binding
  - `app/pii.py` extra PII patterns
- [x] `python scripts/validate_logs.py` passes with:
  - Estimated Score: `100/100`
  - Missing required fields: `0`
  - Missing enrichment: `0`
  - PII leaks: `0`
- [x] Langfuse runtime compatibility fixed:
  - Removed deprecated `update_current_trace` usage (Langfuse v4+)
  - Trace attributes now propagated via `propagate_attributes(...)`
- [x] Alert rules file has at least 3 rules:
  - `high_latency_p95`
  - `high_error_rate`
  - `cost_budget_spike`
- [x] SLO file has required SLI keys:
  - `latency_p95_ms`
  - `error_rate_pct`
  - `daily_cost_usd`
  - `quality_score_avg`

## 2) Missing grading criteria (must complete before submission)

### Group criteria (60%)

- [ ] Tracing evidence:
  - Langfuse trace list screenshot with `>= 10 traces`
  - One full trace waterfall screenshot
- [ ] Dashboard evidence:
  - One screenshot showing all 6 required panels
  - Visible units and threshold/SLO line
- [ ] Dashboard implementation itself:
  - Build a real monitoring board (Grafana/Looker Studio/Google Sheets acceptable)
  - Use `/metrics` data source and map all 6 required panels
- [ ] Alert evidence:
  - Screenshot of alert rules and runbook link
- [ ] Incident response write-up:
  - Scenario name, symptoms, root cause, fix action, preventive measure
- [ ] Live demo readiness:
  - 3-5 min flow that explains `Metrics -> Traces -> Logs`

### Individual criteria (40%)

- [ ] `docs/blueprint-template.md` fully filled for each member
- [ ] Each member has at least one clear commit/PR evidence link
- [ ] Each member can explain own owned part in demo Q&A

## 3) Owner checklist by member

### Member A (Logging & PII)

- [ ] Show log line with `correlation_id`
- [ ] Show log line with PII redaction (`[REDACTED_*]`)
- [ ] Add own commit link under member section in blueprint report

### Member B (Tracing & Enrichment)

- [ ] Show trace list with `>= 10 traces`
- [ ] Show one trace waterfall and explain key span
- [ ] Add own commit link under member section in blueprint report

### Member C (SLO & Alerts)

- [ ] Confirm SLO table values and current values in report
- [ ] Show `config/alert_rules.yaml` screenshot + runbook link
- [ ] Add own commit link under member section in blueprint report

### Member D (Load test & Incident)

- [ ] Run load test and incident injection (`rag_slow` recommended)
- [ ] Capture before/after behavior in metrics or traces
- [ ] Add own commit link under member section in blueprint report

### Member E (Dashboard & Report)

- [ ] Capture dashboard screenshot with all 6 panels
- [ ] Fill all report placeholders and verify no tag left blank
- [ ] Final consistency check across screenshots, metrics, and report text

## 4) Submission gate (final pass/fail)

Before submission, all lines below must be TRUE:

- [ ] `VALIDATE_LOGS_FINAL_SCORE >= 80` (current: `100/100`)
- [ ] `TOTAL_TRACES_COUNT >= 10` (must be proven by screenshot)
- [ ] Dashboard has all 6 required panels (must be proven by screenshot)
- [ ] Blueprint report has full member list and evidence links
- [ ] At least one commit/PR evidence per member

## 5) Quick command pack

```bash
python scripts/load_test.py --concurrency 5
python scripts/validate_logs.py
python scripts/inject_incident.py --scenario rag_slow
python scripts/load_test.py --concurrency 5
python scripts/inject_incident.py --scenario rag_slow --disable
```

## 6) Group-only docs to update (skip individual docs for now)

- [ ] `docs/blueprint-template.md`:
  - Fill sections 1-4 only (group metadata, group performance, technical evidence, incident response)
  - Leave section 5 (individual contributions) blank until team is ready
- [ ] `docs/evidence/README.md`:
  - Ensure all required screenshot files exist with exact names
- [ ] `docs/dashboard-spec.md`:
  - Verify final dashboard matches all quality constraints before screenshot
