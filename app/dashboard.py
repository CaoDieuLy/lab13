from __future__ import annotations


def render_dashboard_html() -> str:
    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Day 13 Observability Dashboard</title>
  <style>
    :root {
      --bg: #f6f8fb;
      --panel: #ffffff;
      --ink: #1b2430;
      --muted: #5b6675;
      --line: #d8dee7;
      --accent: #1d9bf0;
      --warn: #f59e0b;
      --good: #16a34a;
      --bad: #dc2626;
      --radius: 8px;
    }

    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Segoe UI", Tahoma, Arial, sans-serif;
      background: var(--bg);
      color: var(--ink);
    }

    .wrap {
      max-width: 1200px;
      margin: 0 auto;
      padding: 20px;
    }

    .top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 16px;
      flex-wrap: wrap;
    }

    h1 {
      margin: 0;
      font-size: 24px;
      font-weight: 700;
      line-height: 1.2;
    }

    .meta {
      color: var(--muted);
      font-size: 14px;
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(12, minmax(0, 1fr));
      gap: 12px;
    }

    .summary-grid {
      display: grid;
      grid-template-columns: repeat(12, minmax(0, 1fr));
      gap: 12px;
      margin-bottom: 12px;
    }

    .summary-card {
      grid-column: span 3;
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: var(--radius);
      padding: 10px 12px;
    }

    .summary-title {
      font-size: 12px;
      color: var(--muted);
      margin-bottom: 4px;
    }

    .summary-value {
      font-size: 18px;
      font-weight: 700;
      line-height: 1.2;
    }

    .control-card {
      grid-column: span 3;
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: var(--radius);
      padding: 10px 12px;
      display: flex;
      align-items: center;
      gap: 8px;
      justify-content: flex-end;
      flex-wrap: wrap;
    }

    .btn {
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #ffffff;
      color: var(--ink);
      padding: 6px 10px;
      font-size: 12px;
      cursor: pointer;
    }

    .btn:active {
      transform: translateY(1px);
    }

    .panel {
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: var(--radius);
      padding: 12px;
      min-height: 190px;
    }

    .panel h2 {
      margin: 0 0 8px 0;
      font-size: 16px;
      line-height: 1.2;
    }

    .span-6 { grid-column: span 6; }
    .span-4 { grid-column: span 4; }

    .kpi {
      display: flex;
      flex-wrap: wrap;
      gap: 10px 14px;
      margin: 8px 0 8px 0;
      color: var(--muted);
      font-size: 13px;
    }

    .kpi b {
      color: var(--ink);
      margin-right: 4px;
    }

    .canvas {
      width: 100%;
      height: 120px;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #fff;
    }

    .badge {
      display: inline-block;
      padding: 3px 8px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 600;
      border: 1px solid var(--line);
      background: #f9fafb;
    }

    .ok { color: var(--good); border-color: #bbf7d0; background: #f0fdf4; }
    .bad { color: var(--bad); border-color: #fecaca; background: #fef2f2; }

    ul {
      margin: 8px 0 0 18px;
      padding: 0;
      font-size: 13px;
      color: var(--muted);
      max-height: 85px;
      overflow: auto;
    }

    .bar-wrap {
      height: 22px;
      background: #eef2f7;
      border: 1px solid var(--line);
      border-radius: 6px;
      overflow: hidden;
      margin-top: 8px;
    }

    .bar {
      height: 100%;
      background: linear-gradient(90deg, #0ea5e9 0%, #2563eb 100%);
      color: #fff;
      font-size: 12px;
      line-height: 20px;
      padding: 0 8px;
      white-space: nowrap;
    }

    @media (max-width: 920px) {
      .span-6, .span-4 { grid-column: span 12; }
      .summary-card, .control-card { grid-column: span 12; }
    }
  </style>
</head>
<body>
  <main class="wrap">
    <section class="top">
      <h1>Day 13 Observability Dashboard</h1>
      <div class="meta">
        <span>Default range: last 1 hour</span> |
        <span>Auto refresh: 15s</span> |
        <span id="last-updated">Last updated: --</span>
      </div>
    </section>

    <section class="summary-grid">
      <article class="summary-card">
        <div class="summary-title">Latency SLO Health (P95 <= 3000ms)</div>
        <div class="summary-value" id="summary-latency-health">Healthy</div>
      </article>
      <article class="summary-card">
        <div class="summary-title">Error SLO Health (<= 2%)</div>
        <div class="summary-value" id="summary-error-health">Healthy</div>
      </article>
      <article class="summary-card">
        <div class="summary-title">Daily Budget Usage</div>
        <div class="summary-value" id="summary-budget-usage">0.0%</div>
      </article>
      <article class="control-card">
        <button id="refresh-btn" class="btn" type="button">Refresh now</button>
        <button id="pause-btn" class="btn" type="button">Pause</button>
      </article>
    </section>

    <section class="grid">
      <article class="panel span-6">
        <h2>1) Latency P50 / P95 / P99 (ms)</h2>
        <div class="kpi">
          <span><b>P50:</b><span id="lat-p50">0</span> ms</span>
          <span><b>P95:</b><span id="lat-p95">0</span> ms</span>
          <span><b>P99:</b><span id="lat-p99">0</span> ms</span>
          <span><b>SLO line:</b>3000 ms</span>
          <span id="lat-slo-badge" class="badge ok">Within SLO</span>
        </div>
        <canvas id="latency-chart" class="canvas" width="560" height="120"></canvas>
      </article>

      <article class="panel span-6">
        <h2>2) Traffic (requests + QPS)</h2>
        <div class="kpi">
          <span><b>Total requests:</b><span id="traffic-total">0</span></span>
          <span><b>Estimated QPS:</b><span id="traffic-qps">0.00</span></span>
        </div>
        <canvas id="traffic-chart" class="canvas" width="560" height="120"></canvas>
      </article>

      <article class="panel span-4">
        <h2>3) Error Rate + Breakdown</h2>
        <div class="kpi">
          <span><b>Error rate:</b><span id="err-rate">0.00</span>%</span>
          <span><b>Threshold:</b>2.00%</span>
          <span id="err-badge" class="badge ok">Healthy</span>
        </div>
        <canvas id="error-chart" class="canvas" width="360" height="120"></canvas>
        <ul id="error-breakdown"></ul>
      </article>

      <article class="panel span-4">
        <h2>4) Cost Over Time (USD)</h2>
        <div class="kpi">
          <span><b>Avg cost/request:</b>$<span id="cost-avg">0.0000</span></span>
          <span><b>Total cost:</b>$<span id="cost-total">0.0000</span></span>
          <span><b>Daily budget line:</b>$2.5</span>
        </div>
        <canvas id="cost-chart" class="canvas" width="360" height="120"></canvas>
      </article>

      <article class="panel span-4">
        <h2>5) Tokens In / Out</h2>
        <div class="kpi">
          <span><b>Input:</b><span id="tokens-in">0</span></span>
          <span><b>Output:</b><span id="tokens-out">0</span></span>
          <span><b>Out/In ratio:</b><span id="tokens-ratio">0.00</span></span>
        </div>
        <div class="bar-wrap"><div id="tokens-bar" class="bar" style="width:0%">0%</div></div>
        <canvas id="tokens-chart" class="canvas" width="360" height="120"></canvas>
      </article>

      <article class="panel span-12">
        <h2>6) Quality Proxy</h2>
        <div class="kpi">
          <span><b>Quality avg:</b><span id="quality-avg">0.00</span></span>
          <span><b>Threshold line:</b>0.75</span>
          <span id="quality-badge" class="badge ok">On target</span>
        </div>
        <canvas id="quality-chart" class="canvas" width="1120" height="120"></canvas>
      </article>
    </section>
  </main>

  <script>
    const REFRESH_MS = 15000;
    const WINDOW_MS = 60 * 60 * 1000;
    const LATENCY_SLO_MS = 3000;
    const ERROR_THRESHOLD_PCT = 2.0;
    const QUALITY_THRESHOLD = 0.75;
    const DAILY_BUDGET_USD = 2.5;
    let isPaused = false;

    const history = [];

    function sumObjectValues(obj) {
      return Object.values(obj || {}).reduce((acc, n) => acc + Number(n || 0), 0);
    }

    function fmtTime(ts) {
      const d = new Date(ts);
      return d.toLocaleTimeString();
    }

    function clamp(v, min, max) {
      return Math.max(min, Math.min(max, v));
    }

    function drawSeries(canvasId, values, options = {}) {
      const canvas = document.getElementById(canvasId);
      const ctx = canvas.getContext("2d");
      const w = canvas.width;
      const h = canvas.height;
      const pad = 20;

      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(0, 0, w, h);

      ctx.strokeStyle = "#d8dee7";
      ctx.lineWidth = 1;
      ctx.strokeRect(0.5, 0.5, w - 1, h - 1);

      const minY = options.minY ?? 0;
      let maxY = options.maxY ?? Math.max(1, ...values, options.threshold ?? 0);
      if (maxY <= minY) {
        maxY = minY + 1;
      }

      if (typeof options.threshold === "number") {
        const y = pad + ((maxY - options.threshold) / (maxY - minY)) * (h - 2 * pad);
        ctx.strokeStyle = "#f59e0b";
        ctx.setLineDash([4, 4]);
        ctx.beginPath();
        ctx.moveTo(pad, y);
        ctx.lineTo(w - pad, y);
        ctx.stroke();
        ctx.setLineDash([]);
      }

      if (values.length < 2) {
        return;
      }

      ctx.strokeStyle = options.color || "#1d9bf0";
      ctx.lineWidth = 2;
      ctx.beginPath();

      for (let i = 0; i < values.length; i += 1) {
        const x = pad + (i / (values.length - 1)) * (w - 2 * pad);
        const y = pad + ((maxY - values[i]) / (maxY - minY)) * (h - 2 * pad);
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();
    }

    function renderErrorBreakdown(breakdown) {
      const el = document.getElementById("error-breakdown");
      const entries = Object.entries(breakdown || {});
      if (!entries.length) {
        el.innerHTML = "<li>No errors recorded</li>";
        return;
      }
      el.innerHTML = entries
        .map(([k, v]) => "<li><b>" + k + "</b>: " + v + "</li>")
        .join("");
    }

    function updateBadges(latP95, errorRate, qualityAvg) {
      const latBadge = document.getElementById("lat-slo-badge");
      latBadge.className = "badge " + (latP95 <= LATENCY_SLO_MS ? "ok" : "bad");
      latBadge.textContent = latP95 <= LATENCY_SLO_MS ? "Within SLO" : "SLO breach";

      const errBadge = document.getElementById("err-badge");
      errBadge.className = "badge " + (errorRate <= ERROR_THRESHOLD_PCT ? "ok" : "bad");
      errBadge.textContent = errorRate <= ERROR_THRESHOLD_PCT ? "Healthy" : "High error rate";

      const qBadge = document.getElementById("quality-badge");
      qBadge.className = "badge " + (qualityAvg >= QUALITY_THRESHOLD ? "ok" : "bad");
      qBadge.textContent = qualityAvg >= QUALITY_THRESHOLD ? "On target" : "Below target";
    }

    function updateSummary(latP95, errorRate, totalCost) {
      const latencyHealth = document.getElementById("summary-latency-health");
      const errorHealth = document.getElementById("summary-error-health");
      const budgetUsage = document.getElementById("summary-budget-usage");

      latencyHealth.textContent = latP95 <= LATENCY_SLO_MS ? "Healthy" : "At risk";
      latencyHealth.style.color = latP95 <= LATENCY_SLO_MS ? "#16a34a" : "#dc2626";

      errorHealth.textContent = errorRate <= ERROR_THRESHOLD_PCT ? "Healthy" : "At risk";
      errorHealth.style.color = errorRate <= ERROR_THRESHOLD_PCT ? "#16a34a" : "#dc2626";

      const usedPct = DAILY_BUDGET_USD > 0 ? (totalCost / DAILY_BUDGET_USD) * 100 : 0;
      budgetUsage.textContent = usedPct.toFixed(1) + "%";
      budgetUsage.style.color = usedPct <= 100 ? "#16a34a" : "#dc2626";
    }

    function updateDashboard(sample) {
      const prev = history.length ? history[history.length - 1] : null;
      const errorCount = sumObjectValues(sample.error_breakdown);
      const errorRate = sample.traffic > 0 ? (errorCount / sample.traffic) * 100 : 0;
      const qps = prev ? (sample.traffic - prev.traffic) / ((sample.ts - prev.ts) / 1000) : 0;

      history.push({
        ts: sample.ts,
        latency_p50: sample.latency_p50,
        latency_p95: sample.latency_p95,
        latency_p99: sample.latency_p99,
        traffic: sample.traffic,
        qps: Math.max(0, qps),
        error_rate_pct: errorRate,
        avg_cost_usd: sample.avg_cost_usd,
        total_cost_usd: sample.total_cost_usd,
        tokens_in_total: sample.tokens_in_total,
        tokens_out_total: sample.tokens_out_total,
        quality_avg: sample.quality_avg,
        error_breakdown: sample.error_breakdown || {}
      });

      const cutoff = sample.ts - WINDOW_MS;
      while (history.length && history[0].ts < cutoff) {
        history.shift();
      }

      document.getElementById("last-updated").textContent = "Last updated: " + fmtTime(sample.ts);
      document.getElementById("lat-p50").textContent = Number(sample.latency_p50).toFixed(0);
      document.getElementById("lat-p95").textContent = Number(sample.latency_p95).toFixed(0);
      document.getElementById("lat-p99").textContent = Number(sample.latency_p99).toFixed(0);
      document.getElementById("traffic-total").textContent = Number(sample.traffic).toString();
      document.getElementById("traffic-qps").textContent = Math.max(0, qps).toFixed(2);
      document.getElementById("err-rate").textContent = errorRate.toFixed(2);
      document.getElementById("cost-avg").textContent = Number(sample.avg_cost_usd).toFixed(4);
      document.getElementById("cost-total").textContent = Number(sample.total_cost_usd).toFixed(4);
      document.getElementById("tokens-in").textContent = Number(sample.tokens_in_total).toString();
      document.getElementById("tokens-out").textContent = Number(sample.tokens_out_total).toString();
      document.getElementById("quality-avg").textContent = Number(sample.quality_avg).toFixed(2);

      const inTokens = Number(sample.tokens_in_total);
      const outTokens = Number(sample.tokens_out_total);
      const ratio = inTokens > 0 ? outTokens / inTokens : 0;
      document.getElementById("tokens-ratio").textContent = ratio.toFixed(2);

      const totalTokens = inTokens + outTokens;
      const outPct = totalTokens > 0 ? (outTokens / totalTokens) * 100 : 0;
      const bar = document.getElementById("tokens-bar");
      bar.style.width = clamp(outPct, 0, 100).toFixed(1) + "%";
      bar.textContent = "Output share " + outPct.toFixed(1) + "%";

      updateBadges(sample.latency_p95, errorRate, sample.quality_avg);
      updateSummary(sample.latency_p95, errorRate, sample.total_cost_usd);
      renderErrorBreakdown(sample.error_breakdown || {});

      drawSeries("latency-chart", history.map(x => x.latency_p95), {
        minY: 0,
        threshold: LATENCY_SLO_MS,
        color: "#1d9bf0"
      });
      drawSeries("traffic-chart", history.map(x => x.traffic), {
        minY: 0,
        color: "#0ea5e9"
      });
      drawSeries("error-chart", history.map(x => x.error_rate_pct), {
        minY: 0,
        threshold: ERROR_THRESHOLD_PCT,
        color: "#dc2626"
      });
      drawSeries("cost-chart", history.map(x => x.total_cost_usd), {
        minY: 0,
        threshold: DAILY_BUDGET_USD,
        color: "#7c3aed"
      });
      drawSeries("tokens-chart", history.map(x => x.tokens_out_total), {
        minY: 0,
        color: "#2563eb"
      });
      drawSeries("quality-chart", history.map(x => x.quality_avg), {
        minY: 0,
        maxY: 1,
        threshold: QUALITY_THRESHOLD,
        color: "#16a34a"
      });
    }

    async function fetchMetrics() {
      if (isPaused) return;
      try {
        const res = await fetch("/metrics", { cache: "no-store" });
        if (!res.ok) return;
        const payload = await res.json();
        updateDashboard({ ...payload, ts: Date.now() });
      } catch (_) {
        // Keep previous dashboard state if network call fails.
      }
    }

    fetchMetrics();
    setInterval(fetchMetrics, REFRESH_MS);

    document.getElementById("refresh-btn").addEventListener("click", fetchMetrics);
    document.getElementById("pause-btn").addEventListener("click", function () {
      isPaused = !isPaused;
      this.textContent = isPaused ? "Resume" : "Pause";
    });
  </script>
</body>
</html>
"""
