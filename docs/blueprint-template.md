# Day 13 Observability Lab Report

> **Instruction**: Fill in all sections below. This report is designed to be parsed by an automated grading assistant. Ensure all tags (e.g., `[GROUP_NAME]`) are preserved.

## 1. Team Metadata
- [GROUP_NAME]: 
- [REPO_URL]: 
- [MEMBERS]:
  - Member A: [Name] | Role: Logging & PII
  - Member B: [Name] | Role: Tracing & Enrichment
  - Member C: [Name] | Role: SLO & Alerts
  - Member D: [Name] | Role: Load Test & Dashboard
  - Member E: [Name] | Role: Demo & Report

---

## 2. Group Performance (Auto-Verified)
- [VALIDATE_LOGS_FINAL_SCORE]: 100/100
- [TOTAL_TRACES_COUNT]: (Fill from Langfuse trace list screenshot, must be >= 10)
- [PII_LEAKS_FOUND]: 0

---

## 3. Technical Evidence (Group)

### 3.1 Logging & Tracing
- [EVIDENCE_CORRELATION_ID_SCREENSHOT]: [docs/evidence/03-logs-correlation-id.png]
- [EVIDENCE_PII_REDACTION_SCREENSHOT]: [docs/evidence/04-logs-pii-redaction.png]
- [EVIDENCE_TRACE_WATERFALL_SCREENSHOT]: [docs/evidence/02-langfuse-trace-waterfall.png]
- [TRACE_WATERFALL_EXPLANATION]: (Briefly explain one interesting span in your trace)

### 3.2 Dashboard & SLOs
- [DASHBOARD_6_PANELS_SCREENSHOT]: [docs/evidence/05-dashboard-6-panels.png]
- [SLO_TABLE]:
| SLI | Target | Window | Current Value |
|---|---:|---|---:|
| Latency P95 | < 3000ms | 28d | |
| Error Rate | < 2% | 28d | |
| Cost Budget | < $2.5/day | 1d | |

### 3.3 Alerts & Runbook
- [ALERT_RULES_SCREENSHOT]: [docs/evidence/06-alert-rules-runbook.png]
- [SAMPLE_RUNBOOK_LINK]: [docs/alerts.md#1-high-latency-p95]

---

## 4. Incident Response (Group)
- [SCENARIO_NAME]: rag_slow
- [SYMPTOMS_OBSERVED]: Latency P95 rises sharply during incident window.
- [ROOT_CAUSE_PROVED_BY]: (List specific Trace ID or Log Line)
- [FIX_ACTION]: Disable incident toggle and apply retrieval fallback/truncation policy.
- [PREVENTIVE_MEASURE]: Keep P95 alert + dashboard threshold + regular incident drill.

---

## 5. Individual Contributions & Evidence

> Fill Section 5 when each member is ready with personal commit/PR evidence.

### [MEMBER_A_NAME]
- [TASKS_COMPLETED]: 
- [EVIDENCE_LINK]: (Link to specific commit or PR)

### [MEMBER_B_NAME]
- [TASKS_COMPLETED]: 
- [EVIDENCE_LINK]: 

### [MEMBER_C_NAME]
- [TASKS_COMPLETED]: 
- [EVIDENCE_LINK]: 

### [MEMBER_D_NAME]
- [TASKS_COMPLETED]: 
- [EVIDENCE_LINK]: 

### [MEMBER_E_NAME]
- [TASKS_COMPLETED]: 
- [EVIDENCE_LINK]: 

---

## 6. Bonus Items (Optional)
- [BONUS_COST_OPTIMIZATION]: (Use `data/bonus_report.json` + screenshot `docs/evidence/08-cost-before-after.png`)
- [BONUS_AUDIT_LOGS]: (Use `data/audit.jsonl` + screenshot `docs/evidence/10-audit-log-proof.png`)
- [BONUS_CUSTOM_METRIC]: (Automation proof from `scripts/bonus_automation.py` + screenshot `docs/evidence/11-bonus-automation-output.png`)
