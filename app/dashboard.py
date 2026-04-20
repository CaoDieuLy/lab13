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
      --bg: #eef3f8;
      --surface: #ffffff;
      --ink: #172033;
      --muted: #5b677a;
      --line: #d7e0eb;
      --teal: #0891b2;
      --green: #16a34a;
      --orange: #d97706;
      --red: #dc2626;
      --blue: #2563eb;
      --radius: 8px;
    }

    * { box-sizing: border-box; }

    body {
      margin: 0;
      font-family: "Segoe UI", Tahoma, Arial, sans-serif;
      background: var(--bg);
      color: var(--ink);
    }

    .page {
      width: min(1240px, 100%);
      margin: 0 auto;
      padding: 18px;
    }

    .header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      margin-bottom: 12px;
    }

    h1 {
      margin: 0;
      font-size: 30px;
      line-height: 1.15;
      font-weight: 750;
      color: #0f1e35;
    }

    .sub {
      color: var(--muted);
      font-size: 14px;
    }

    .toolbar {
      display: grid;
      grid-template-columns: repeat(12, minmax(0, 1fr));
      gap: 10px;
      margin-bottom: 12px;
    }

    .tool-card {
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: var(--radius);
      padding: 10px;
      grid-column: span 3;
      min-height: 68px;
    }

    .tool-title {
      font-size: 12px;
      color: var(--muted);
      margin-bottom: 6px;
    }

    .tool-value {
      font-size: 20px;
      line-height: 1.1;
      font-weight: 740;
    }

    .tool-value.good { color: var(--green); }
    .tool-value.warn { color: var(--orange); }
    .tool-value.bad { color: var(--red); }

    .controls {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .controls label {
      font-size: 12px;
      color: var(--muted);
    }

    select, button {
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #fff;
      color: var(--ink);
      height: 32px;
      padding: 0 10px;
      font-size: 13px;
    }

    button {
      cursor: pointer;
      font-weight: 600;
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(12, minmax(0, 1fr));
      gap: 12px;
    }

    .panel {
      grid-column: span 4;
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: var(--radius);
      padding: 12px;
      min-height: 206px;
    }

    .panel.wide { grid-column: span 6; }
    .panel.full { grid-column: span 12; }

    .panel h2 {
      margin: 0 0 8px;
      font-size: 16px;
      line-height: 1.25;
    }

    .stats {
      display: flex;
      flex-wrap: wrap;
      gap: 10px 14px;
      margin: 0 0 8px;
      font-size: 13px;
      color: var(--muted);
    }

    .stats b { color: var(--ink); }

    .legend {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      margin-right: 10px;
      color: var(--muted);
      font-size: 12px;
    }

    .dot {
      width: 9px;
      height: 9px;
      border-radius: 50%;
      display: inline-block;
    }

    .badge {
      display: inline-flex;
      align-items: center;
      height: 24px;
      padding: 0 8px;
      border: 1px solid var(--line);
      border-radius: 6px;
      font-size: 12px;
      font-weight: 700;
      background: #f8fbff;
    }

    .badge.good { color: var(--green); border-color: #c2f0d3; background: #f1fdf5; }
    .badge.bad { color: var(--red); border-color: #fecaca; background: #fff1f2; }

    .canvas {
      width: 100%;
      height: 125px;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #fff;
    }

    .list {
      margin: 8px 0 0 16px;
      padding: 0;
      max-height: 90px;
      overflow: auto;
      color: var(--muted);
      font-size: 13px;
    }

    .bar-wrap {
      margin-top: 8px;
      height: 24px;
      border-radius: 6px;
      border: 1px solid var(--line);
      background: #edf3fb;
      overflow: hidden;
    }

    .bar {
      height: 100%;
      min-width: 0;
      max-width: 100%;
      background: linear-gradient(90deg, #0ea5e9 0%, #2563eb 100%);
      color: #fff;
      display: flex;
      align-items: center;
      padding: 0 8px;
      font-size: 12px;
      font-weight: 700;
      white-space: nowrap;
    }

    @media (max-width: 980px) {
      .tool-card { grid-column: span 6; }
      .panel, .panel.wide, .panel.full { grid-column: span 12; }
      h1 { font-size: 24px; }
    }
  </style>
</head>
<body>
  <main class="page">
    <section class="header">
      <h1>Day 13 Observability Dashboard</h1>
      <div class="sub">
        <span id="active-window">Window: 1h</span> |
        <span id="active-refresh">Refresh: 15s</span> |
        <span id="last-updated">Last updated: --</span>
      </div>
    </section>

    <section class="toolbar">
      <article class="tool-card">
        <div class="tool-title">Latency SLO (P95 <= 3000ms)</div>
        <div class="tool-value good" id="summary-latency">Healthy</div>
      </article>
      <article class="tool-card">
        <div class="tool-title">Error SLO (<= 2.0%)</div>
        <div class="tool-value good" id="summary-error">Healthy</div>
      </article>
      <article class="tool-card">
        <div class="tool-title">Budget Usage ($2.5/day)</div>
        <div class="tool-value good" id="summary-budget">0.0%</div>
      </article>
      <article class="tool-card">
        <div class="controls">
          <label for="window-select">Window</label>
          <select id="window-select">
            <option value="900">15m</option>
            <option value="3600" selected>1h</option>
            <option value="21600">6h</option>
          </select>
          <label for="refresh-select">Refresh</label>
          <select id="refresh-select">
            <option value="5000">5s</option>
            <option value="15000" selected>15s</option>
            <option value="30000">30s</option>
          </select>
          <button id="refresh-btn" type="button">Refresh</button>
          <button id="pause-btn" type="button">Pause</button>
        </div>
      </article>
    </section>

    <section class="grid">
      <article class="panel wide">
        <h2>1) Latency P50 / P95 / P99 (ms)</h2>
        <div class="stats">
          <span><b>P50:</b> <span id="lat-p50">0</span> ms</span>
          <span><b>P95:</b> <span id="lat-p95">0</span> ms</span>
          <span><b>P99:</b> <span id="lat-p99">0</span> ms</span>
          <span><b>SLO line:</b> 3000 ms</span>
          <span id="lat-badge" class="badge good">Within SLO</span>
          <span class="legend"><span class="dot" style="background:#0ea5e9"></span>P50</span>
          <span class="legend"><span class="dot" style="background:#2563eb"></span>P95</span>
          <span class="legend"><span class="dot" style="background:#7c3aed"></span>P99</span>
        </div>
        <canvas id="chart-latency" class="canvas" width="580" height="125"></canvas>
      </article>

      <article class="panel wide">
        <h2>2) Traffic (requests + QPS)</h2>
        <div class="stats">
          <span><b>Total requests:</b> <span id="traffic-total">0</span></span>
          <span><b>Estimated QPS:</b> <span id="traffic-qps">0.00</span></span>
        </div>
        <canvas id="chart-traffic" class="canvas" width="580" height="125"></canvas>
      </article>

      <article class="panel">
        <h2>3) Error Rate + Breakdown</h2>
        <div class="stats">
          <span><b>Error rate:</b> <span id="err-rate">0.00</span>%</span>
          <span><b>Threshold:</b> 2.00%</span>
          <span><b>4xx:</b> <span id="err-4xx">0</span></span>
          <span><b>5xx:</b> <span id="err-5xx">0</span></span>
          <span id="err-badge" class="badge good">Healthy</span>
          <span class="legend"><span class="dot" style="background:#dc2626"></span>Error rate line</span>
          <span class="legend"><span class="dot" style="background:#f59e0b"></span>Bar breakdown</span>
        </div>
        <canvas id="chart-error" class="canvas" width="380" height="125"></canvas>
        <ul id="error-list" class="list"></ul>
      </article>

      <article class="panel">
        <h2>4) Cost Over Time (USD)</h2>
        <div class="stats">
          <span><b>Avg cost/request:</b> $<span id="cost-avg">0.0000</span></span>
          <span><b>Total cost:</b> $<span id="cost-total">0.0000</span></span>
          <span><b>Budget line:</b> $2.5</span>
        </div>
        <canvas id="chart-cost" class="canvas" width="380" height="125"></canvas>
      </article>

      <article class="panel">
        <h2>5) Tokens In / Out (Stacked Bar)</h2>
        <div class="stats">
          <span><b>Input:</b> <span id="tok-in">0</span></span>
          <span><b>Output:</b> <span id="tok-out">0</span></span>
          <span><b>Out/In:</b> <span id="tok-ratio">0.00</span></span>
          <span class="legend"><span class="dot" style="background:#0ea5e9"></span>Input</span>
          <span class="legend"><span class="dot" style="background:#2563eb"></span>Output</span>
        </div>
        <div class="bar-wrap"><div id="tok-bar" class="bar" style="width:0%">Output 0%</div></div>
        <canvas id="chart-token" class="canvas" width="380" height="125"></canvas>
      </article>

      <article class="panel full">
        <h2>6) Quality Proxy (Gauge)</h2>
        <div class="stats">
          <span><b>Quality avg:</b> <span id="quality-avg">0.00</span></span>
          <span><b>Threshold line:</b> 0.75</span>
          <span id="quality-badge" class="badge good">On target</span>
        </div>
        <canvas id="chart-quality" class="canvas" width="1180" height="125"></canvas>
      </article>
    </section>
  </main>

  <script>
    const LATENCY_SLO = 3000;
    const ERROR_SLO = 2.0;
    const QUALITY_SLO = 0.75;
    const DAILY_BUDGET = 2.5;
    const WINDOW_OPTIONS = [900, 3600, 21600];
    const REFRESH_OPTIONS = [5000, 15000, 30000];

    function normalizeChoice(value, allowed, fallback) {
      return allowed.includes(value) ? value : fallback;
    }

    let paused = false;
    let refreshTimer = null;
    let windowSeconds = normalizeChoice(Number(localStorage.getItem("dash_window_seconds") || 3600), WINDOW_OPTIONS, 3600);
    let refreshMs = normalizeChoice(Number(localStorage.getItem("dash_refresh_ms") || 15000), REFRESH_OPTIONS, 15000);

    const state = {
      points: [],
      current: null
    };

    function setText(id, value) {
      const el = document.getElementById(id);
      if (el) el.textContent = value;
    }

    function setBadge(id, ok, okText, badText) {
      const el = document.getElementById(id);
      if (!el) return;
      el.className = "badge " + (ok ? "good" : "bad");
      el.textContent = ok ? okText : badText;
    }

    function fmtTime(tsMs) {
      return new Date(tsMs).toLocaleTimeString();
    }

    function fmtWindow(seconds) {
      if (seconds >= 3600) return (seconds / 3600) + "h";
      return Math.round(seconds / 60) + "m";
    }

    function fmtRefresh(ms) {
      return Math.round(ms / 1000) + "s";
    }

    function updateControlSummary() {
      setText("active-window", "Window: " + fmtWindow(windowSeconds));
      setText("active-refresh", "Refresh: " + fmtRefresh(refreshMs));
    }

    function parseErrorCount(point) {
      const breakdown = point.error_breakdown || {};
      return Object.values(breakdown).reduce((a, b) => a + Number(b || 0), 0);
    }

    function classifyErrorBuckets(breakdown) {
      const buckets = { "4xx": 0, "5xx": 0, "other": 0 };
      for (const [name, rawCount] of Object.entries(breakdown || {})) {
        const count = Number(rawCount || 0);
        const key = String(name || "").toLowerCase();
        if (/\\b4\\d\\d\\b/.test(key) || key.includes("4xx") || key.includes("client")) {
          buckets["4xx"] += count;
        } else if (/\\b5\\d\\d\\b/.test(key) || key.includes("5xx") || key.includes("server")) {
          buckets["5xx"] += count;
        } else {
          buckets.other += count;
        }
      }
      return buckets;
    }

    function calcSeries(points) {
      return points.map((p, idx) => {
        const prev = idx > 0 ? points[idx - 1] : null;
        const errorCount = parseErrorCount(p);
        const errorRate = p.traffic > 0 ? (errorCount / p.traffic) * 100 : 0;
        let qps = 0;
        if (prev) {
          const dt = (p.ts_ms - prev.ts_ms) / 1000;
          if (dt > 0) qps = Math.max(0, (p.traffic - prev.traffic) / dt);
        }
        const tokensInDelta = prev ? Math.max(0, p.tokens_in_total - prev.tokens_in_total) : Math.max(0, p.tokens_in_total);
        const tokensOutDelta = prev ? Math.max(0, p.tokens_out_total - prev.tokens_out_total) : Math.max(0, p.tokens_out_total);
        return { ...p, error_rate_pct: errorRate, qps, tokens_in_delta: tokensInDelta, tokens_out_delta: tokensOutDelta };
      });
    }

    function prepareCanvas(canvasId) {
      const canvas = document.getElementById(canvasId);
      if (!canvas) return null;
      const dpr = window.devicePixelRatio || 1;
      const cssWidth = Math.max(240, Math.floor(canvas.clientWidth || canvas.width || 240));
      const cssHeight = Math.max(100, Math.floor(canvas.clientHeight || canvas.height || 100));
      const deviceWidth = Math.floor(cssWidth * dpr);
      const deviceHeight = Math.floor(cssHeight * dpr);
      if (canvas.width !== deviceWidth || canvas.height !== deviceHeight) {
        canvas.width = deviceWidth;
        canvas.height = deviceHeight;
      }
      const ctx = canvas.getContext("2d");
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, cssWidth, cssHeight);
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(0, 0, cssWidth, cssHeight);
      return { ctx, w: cssWidth, h: cssHeight, pad: 18 };
    }

    function drawFrame(ctx, w, h, pad) {
      ctx.strokeStyle = "#d7e0eb";
      ctx.lineWidth = 1;
      ctx.strokeRect(0.5, 0.5, w - 1, h - 1);
      for (let i = 1; i <= 4; i += 1) {
        const y = pad + (i / 4) * (h - 2 * pad);
        ctx.strokeStyle = "#edf2f7";
        ctx.beginPath();
        ctx.moveTo(pad, y);
        ctx.lineTo(w - pad, y);
        ctx.stroke();
      }
    }

    function drawSeries(canvasId, values, { color = "#2563eb", threshold = null, min = 0, max = null } = {}) {
      drawMultiLineSeries(canvasId, [{ values, color }], { threshold, min, max });
    }

    function drawMultiLineSeries(canvasId, lines, { threshold = null, min = 0, max = null } = {}) {
      const frame = prepareCanvas(canvasId);
      if (!frame) return;
      const { ctx, w, h, pad } = frame;
      drawFrame(ctx, w, h, pad);

      const allValues = lines.flatMap(line => line.values || []);
      const safeValues = allValues.length ? allValues : [0];
      const lower = min;
      let upper = max !== null ? max : Math.max(min + 1, Math.max(...safeValues) * 1.2);
      if (upper <= lower) upper = lower + 1;

      if (threshold !== null) {
        const thresholdInRange = threshold >= lower && threshold <= upper;
        const thresholdValue = thresholdInRange ? threshold : upper;
        const yT = pad + ((upper - thresholdValue) / (upper - lower)) * (h - 2 * pad);
        ctx.strokeStyle = "#d97706";
        ctx.setLineDash([4, 4]);
        ctx.beginPath();
        ctx.moveTo(pad, yT);
        ctx.lineTo(w - pad, yT);
        ctx.stroke();
        ctx.setLineDash([]);
      }

      for (const line of lines) {
        const values = line.values && line.values.length ? line.values : [0];
        if (values.length === 1) {
          const y = pad + ((upper - values[0]) / (upper - lower)) * (h - 2 * pad);
          ctx.fillStyle = line.color || "#2563eb";
          ctx.beginPath();
          ctx.arc(w / 2, y, 3, 0, Math.PI * 2);
          ctx.fill();
          continue;
        }

        ctx.strokeStyle = line.color || "#2563eb";
        ctx.lineWidth = 2.2;
        ctx.beginPath();
        for (let i = 0; i < values.length; i += 1) {
          const x = pad + (i / (values.length - 1)) * (w - 2 * pad);
          const y = pad + ((upper - values[i]) / (upper - lower)) * (h - 2 * pad);
          if (i === 0) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
      }
    }

    function drawErrorMixed(canvasId, errorRateValues, buckets) {
      const frame = prepareCanvas(canvasId);
      if (!frame) return;
      const { ctx, w, h, pad } = frame;
      ctx.strokeStyle = "#d7e0eb";
      ctx.lineWidth = 1;
      ctx.strokeRect(0.5, 0.5, w - 1, h - 1);

      const splitX = Math.floor(w * 0.68);
      const lineLeft = pad;
      const lineRight = splitX - 10;
      const lineWidth = Math.max(20, lineRight - lineLeft);
      const lineTop = pad;
      const lineBottom = h - pad;
      const lineHeight = lineBottom - lineTop;

      const safeRates = errorRateValues.length ? errorRateValues : [0];
      const maxRate = Math.max(ERROR_SLO * 1.25, ...safeRates, 1);

      for (let i = 1; i <= 4; i += 1) {
        const y = lineTop + (i / 4) * lineHeight;
        ctx.strokeStyle = "#edf2f7";
        ctx.beginPath();
        ctx.moveTo(lineLeft, y);
        ctx.lineTo(lineRight, y);
        ctx.stroke();
      }

      const thresholdY = lineTop + ((maxRate - ERROR_SLO) / maxRate) * lineHeight;
      ctx.strokeStyle = "#d97706";
      ctx.setLineDash([4, 4]);
      ctx.beginPath();
      ctx.moveTo(lineLeft, thresholdY);
      ctx.lineTo(lineRight, thresholdY);
      ctx.stroke();
      ctx.setLineDash([]);

      if (safeRates.length === 1) {
        const y = lineTop + ((maxRate - safeRates[0]) / maxRate) * lineHeight;
        ctx.fillStyle = "#dc2626";
        ctx.beginPath();
        ctx.arc((lineLeft + lineRight) / 2, y, 3, 0, Math.PI * 2);
        ctx.fill();
      } else {
        ctx.strokeStyle = "#dc2626";
        ctx.lineWidth = 2;
        ctx.beginPath();
        for (let i = 0; i < safeRates.length; i += 1) {
          const x = lineLeft + (i / (safeRates.length - 1)) * lineWidth;
          const y = lineTop + ((maxRate - safeRates[i]) / maxRate) * lineHeight;
          if (i === 0) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
      }

      ctx.strokeStyle = "#d7e0eb";
      ctx.beginPath();
      ctx.moveTo(splitX, pad);
      ctx.lineTo(splitX, h - pad);
      ctx.stroke();

      const categories = ["4xx", "5xx", "other"];
      const values = categories.map(name => Number(buckets[name] || 0));
      const maxBar = Math.max(...values, 1);
      const rightPad = 12;
      const chartLeft = splitX + 10;
      const chartRight = w - rightPad;
      const chartTop = pad + 10;
      const chartBottom = h - pad - 16;
      const chartWidth = chartRight - chartLeft;
      const barArea = chartWidth / categories.length;
      const barWidth = Math.max(12, barArea * 0.58);

      ctx.fillStyle = "#f59e0b";
      ctx.strokeStyle = "#f59e0b";
      ctx.font = "11px Segoe UI, Arial, sans-serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "top";

      for (let i = 0; i < categories.length; i += 1) {
        const value = values[i];
        const barX = chartLeft + i * barArea + (barArea - barWidth) / 2;
        const barHeight = maxBar > 0 ? ((value / maxBar) * (chartBottom - chartTop)) : 0;
        const barY = chartBottom - barHeight;
        ctx.fillRect(barX, barY, barWidth, barHeight);
        ctx.fillStyle = "#5b677a";
        ctx.fillText(categories[i], barX + barWidth / 2, chartBottom + 3);
        ctx.fillStyle = "#f59e0b";
      }
    }

    function compressSeries(valuesA, valuesB, maxPoints) {
      if (valuesA.length <= maxPoints) return { a: valuesA, b: valuesB };
      const step = Math.ceil(valuesA.length / maxPoints);
      const compA = [];
      const compB = [];
      for (let i = 0; i < valuesA.length; i += step) {
        const end = Math.min(valuesA.length, i + step);
        let sumA = 0;
        let sumB = 0;
        for (let j = i; j < end; j += 1) {
          sumA += valuesA[j];
          sumB += valuesB[j];
        }
        compA.push(sumA / (end - i));
        compB.push(sumB / (end - i));
      }
      return { a: compA, b: compB };
    }

    function drawStackedTokenBars(canvasId, inputValues, outputValues) {
      const frame = prepareCanvas(canvasId);
      if (!frame) return;
      const { ctx, w, h, pad } = frame;
      drawFrame(ctx, w, h, pad);

      const compact = compressSeries(inputValues, outputValues, 48);
      const input = compact.a.length ? compact.a : [0];
      const output = compact.b.length ? compact.b : [0];
      const totals = input.map((v, i) => v + output[i]);
      const maxTotal = Math.max(...totals, 1);

      const plotW = w - 2 * pad;
      const plotH = h - 2 * pad;
      const n = totals.length;
      const barSlot = plotW / Math.max(1, n);
      const barWidth = Math.max(2, Math.min(14, barSlot * 0.72));

      for (let i = 0; i < n; i += 1) {
        const total = totals[i];
        const inPart = input[i];
        const outPart = output[i];
        const x = pad + i * barSlot + (barSlot - barWidth) / 2;
        const totalHeight = (total / maxTotal) * plotH;
        const inHeight = total > 0 ? (inPart / total) * totalHeight : 0;
        const outHeight = totalHeight - inHeight;
        const yBase = h - pad;
        ctx.fillStyle = "#0ea5e9";
        ctx.fillRect(x, yBase - inHeight, barWidth, inHeight);
        ctx.fillStyle = "#2563eb";
        ctx.fillRect(x, yBase - inHeight - outHeight, barWidth, outHeight);
      }
    }

    function drawQualityGauge(canvasId, value, threshold) {
      const frame = prepareCanvas(canvasId);
      if (!frame) return;
      const { ctx, w, h } = frame;

      const centerX = w / 2;
      const centerY = h - 18;
      const radius = Math.min(w * 0.38, h * 0.8);
      const start = Math.PI;
      const end = 2 * Math.PI;

      ctx.lineWidth = 14;
      ctx.strokeStyle = "#e5edf6";
      ctx.beginPath();
      ctx.arc(centerX, centerY, radius, start, end);
      ctx.stroke();

      const safeThreshold = Math.max(0, Math.min(1, Number(threshold || 0)));
      const thresholdAngle = start + safeThreshold * Math.PI;
      ctx.strokeStyle = "#f59e0b";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(centerX + (radius - 16) * Math.cos(thresholdAngle), centerY + (radius - 16) * Math.sin(thresholdAngle));
      ctx.lineTo(centerX + (radius + 16) * Math.cos(thresholdAngle), centerY + (radius + 16) * Math.sin(thresholdAngle));
      ctx.stroke();

      const safeValue = Math.max(0, Math.min(1, Number(value || 0)));
      const valueColor = safeValue >= safeThreshold ? "#16a34a" : "#d97706";
      const valueAngle = start + safeValue * Math.PI;

      ctx.strokeStyle = valueColor;
      ctx.lineWidth = 14;
      ctx.beginPath();
      ctx.arc(centerX, centerY, radius, start, valueAngle);
      ctx.stroke();

      ctx.fillStyle = valueColor;
      ctx.font = "700 26px Segoe UI, Arial, sans-serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(safeValue.toFixed(2), centerX, centerY - radius * 0.42);

      ctx.fillStyle = "#5b677a";
      ctx.font = "12px Segoe UI, Arial, sans-serif";
      ctx.fillText("0.00", centerX - radius, centerY + 6);
      ctx.fillText("1.00", centerX + radius, centerY + 6);
      ctx.fillText("target " + safeThreshold.toFixed(2), centerX, centerY - radius + 8);
    }

    function renderErrorBreakdown(current) {
      const el = document.getElementById("error-list");
      if (!el) return;
      const entries = Object.entries(current.error_breakdown || {});
      if (!entries.length) {
        el.innerHTML = "<li>No errors recorded</li>";
        return;
      }
      el.innerHTML = entries.map(([k, v]) => "<li><b>" + k + "</b>: " + v + "</li>").join("");
    }

    function render() {
      if (!state.current) return;
      const series = calcSeries(state.points);
      const cur = series.length ? series[series.length - 1] : { ...state.current, error_rate_pct: 0, qps: 0 };
      const errorBuckets = classifyErrorBuckets(cur.error_breakdown || {});

      setText("last-updated", "Last updated: " + fmtTime(cur.ts_ms || Date.now()));
      updateControlSummary();
      setText("lat-p50", Number(cur.latency_p50).toFixed(0));
      setText("lat-p95", Number(cur.latency_p95).toFixed(0));
      setText("lat-p99", Number(cur.latency_p99).toFixed(0));
      setText("traffic-total", String(cur.traffic));
      setText("traffic-qps", Number(cur.qps).toFixed(2));
      setText("err-rate", Number(cur.error_rate_pct).toFixed(2));
      setText("err-4xx", String(errorBuckets["4xx"]));
      setText("err-5xx", String(errorBuckets["5xx"]));
      setText("cost-avg", Number(cur.avg_cost_usd).toFixed(4));
      setText("cost-total", Number(cur.total_cost_usd).toFixed(4));
      setText("tok-in", String(cur.tokens_in_total));
      setText("tok-out", String(cur.tokens_out_total));
      setText("quality-avg", Number(cur.quality_avg).toFixed(2));

      const ratio = cur.tokens_in_total > 0 ? cur.tokens_out_total / cur.tokens_in_total : 0;
      setText("tok-ratio", ratio.toFixed(2));
      const outPct = (cur.tokens_in_total + cur.tokens_out_total) > 0
        ? (cur.tokens_out_total / (cur.tokens_in_total + cur.tokens_out_total)) * 100
        : 0;
      const bar = document.getElementById("tok-bar");
      bar.style.width = Math.max(0, Math.min(100, outPct)).toFixed(1) + "%";
      bar.textContent = "Output " + outPct.toFixed(1) + "%";

      const latencyOk = cur.latency_p95 <= LATENCY_SLO;
      const errorOk = cur.error_rate_pct <= ERROR_SLO;
      const qualityOk = cur.quality_avg >= QUALITY_SLO;
      const budgetPct = DAILY_BUDGET > 0 ? (cur.total_cost_usd / DAILY_BUDGET) * 100 : 0;
      const budgetOk = budgetPct <= 100;

      setBadge("lat-badge", latencyOk, "Within SLO", "SLO breach");
      setBadge("err-badge", errorOk, "Healthy", "High error rate");
      setBadge("quality-badge", qualityOk, "On target", "Below target");

      const latSummary = document.getElementById("summary-latency");
      latSummary.textContent = latencyOk ? "Healthy" : "At risk";
      latSummary.className = "tool-value " + (latencyOk ? "good" : "bad");
      const errSummary = document.getElementById("summary-error");
      errSummary.textContent = errorOk ? "Healthy" : "At risk";
      errSummary.className = "tool-value " + (errorOk ? "good" : "bad");
      const budgetSummary = document.getElementById("summary-budget");
      budgetSummary.textContent = budgetPct.toFixed(1) + "%";
      budgetSummary.className = "tool-value " + (budgetOk ? "good" : "warn");

      renderErrorBreakdown(cur);

      drawMultiLineSeries(
        "chart-latency",
        [
          { values: series.map(s => s.latency_p50), color: "#0ea5e9" },
          { values: series.map(s => s.latency_p95), color: "#2563eb" },
          { values: series.map(s => s.latency_p99), color: "#7c3aed" }
        ],
        { threshold: LATENCY_SLO, min: 0 }
      );
      drawSeries("chart-traffic", series.map(s => s.traffic), { color: "#2563eb", min: 0 });
      drawErrorMixed("chart-error", series.map(s => s.error_rate_pct), errorBuckets);
      drawSeries("chart-cost", series.map(s => s.total_cost_usd), { color: "#ea580c", threshold: DAILY_BUDGET, min: 0 });
      drawStackedTokenBars("chart-token", series.map(s => s.tokens_in_delta), series.map(s => s.tokens_out_delta));
      drawQualityGauge("chart-quality", cur.quality_avg, QUALITY_SLO);
    }

    async function fetchData() {
      if (paused) return;
      try {
        const url = "/metrics/history?window_seconds=" + windowSeconds + "&max_points=240&_t=" + Date.now();
        const res = await fetch(url, { cache: "no-store" });
        if (!res.ok) return;
        const payload = await res.json();
        state.current = payload.current || null;
        state.points = payload.points || [];
        render();
      } catch (_) {
        // Keep previous render if call fails.
      }
    }

    function restartTimer() {
      if (refreshTimer) clearInterval(refreshTimer);
      refreshTimer = setInterval(fetchData, refreshMs);
    }

    function setupControls() {
      const windowSelect = document.getElementById("window-select");
      const refreshSelect = document.getElementById("refresh-select");
      const refreshBtn = document.getElementById("refresh-btn");
      const pauseBtn = document.getElementById("pause-btn");

      windowSelect.value = String(windowSeconds);
      refreshSelect.value = String(refreshMs);
      updateControlSummary();

      windowSelect.addEventListener("change", () => {
        windowSeconds = normalizeChoice(Number(windowSelect.value), WINDOW_OPTIONS, 3600);
        windowSelect.value = String(windowSeconds);
        localStorage.setItem("dash_window_seconds", String(windowSeconds));
        updateControlSummary();
        fetchData();
      });

      refreshSelect.addEventListener("change", () => {
        refreshMs = normalizeChoice(Number(refreshSelect.value), REFRESH_OPTIONS, 15000);
        refreshSelect.value = String(refreshMs);
        localStorage.setItem("dash_refresh_ms", String(refreshMs));
        updateControlSummary();
        restartTimer();
      });

      refreshBtn.addEventListener("click", () => fetchData());
      pauseBtn.addEventListener("click", () => {
        paused = !paused;
        pauseBtn.textContent = paused ? "Resume" : "Pause";
      });
    }

    setupControls();
    fetchData();
    restartTimer();
    window.addEventListener("resize", render);
  </script>
</body>
</html>
"""
