# Evidence Manifest

Store required screenshots for grading in this folder.

## Required files

1. `01-langfuse-trace-list.png`
   - Must show trace list with at least 10 traces.
2. `02-langfuse-trace-waterfall.png`
   - One complete trace detail waterfall.
3. `03-logs-correlation-id.png`
   - JSON log line showing `correlation_id`.
4. `04-logs-pii-redaction.png`
   - JSON log line showing `[REDACTED_*]`.
5. `05-dashboard-6-panels.png`
   - One view containing all 6 required dashboard panels.
6. `06-alert-rules-runbook.png`
   - Alert rules with runbook link.

## Optional files

- `07-incident-before-after.png`
- `08-cost-before-after.png`
- `09-auto-instrumentation-proof.png`
- `10-audit-log-proof.png`
- `11-bonus-automation-output.png`

## Recommended process

1. Capture all required screenshots.
2. Save files with exact names above.
3. Update `docs/blueprint-template.md` image paths to point to these files.
