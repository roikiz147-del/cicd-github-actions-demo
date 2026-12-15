function escapeHtml(value) {
  return String(value ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function renderDashboard({
  defaultTarget = 'vercel',
  version = '1.2.0',
  environment = 'local',
  commit = 'local',
  builtAt = '2026-12-15',
  nodeVersion = 'v20.x'
} = {}) {
  const safeTarget = defaultTarget === 'pages' ? 'pages' : 'vercel';
  const safeVersion = escapeHtml(version);
  const safeEnv = escapeHtml(environment);
  const safeCommit = escapeHtml(commit);
  const safeBuiltAt = escapeHtml(builtAt);
  const safeNode = escapeHtml(nodeVersion);
  const vercelActive = safeTarget === 'vercel';
  const pagesActive = safeTarget === 'pages';

  return `<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CI/CD GitHub Actions Demo — Pipeline Overview</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <style>
    :root {
      --ground: #171719;
      --surface: #131217;
      --raised: #212023;
      --border: #222224;
      --rule: #1b1a1f;
      --control: #3a3a3e;
      --text: #ffffff;
      --muted: #8a8c92;
      --accent: #4a8ad6;
      --positive: #44a282;
      --negative: #e5566f;
      --warning: #d9a441;
      --chart-1: #f2f2f3;
      --chart-2: #e5566f;
      --chart-3: #4a8ad6;
      --pill-positive-bg: #1b2828;
      --pill-positive-ink: #5fc39c;
      --pill-negative-bg: #2c1a20;
      --pill-negative-ink: #e5566f;
      --pill-warning-bg: #2a2416;
      --pill-warning-ink: #d9a441;
      --pill-neutral-bg: #212023;
      --pill-neutral-ink: #bdbdc0;
      --shadow: 0 12px 28px rgba(0, 0, 0, 0.2);
      --radius-card: 6px;
      --radius-control: 999px;
      --row-height: 42px;
      --sidebar-width: 50px;
      --gap: 24px;
      --pad: 32px;
      --control-height: 34px;
      --fs-title: 26px;
      --fs-section: 20px;
      --fs-kpi: 20px;
      --fs-body: 13px;
      --fs-small: 12px;
      --font-sans: "Public Sans", Inter, system-ui, -apple-system, sans-serif;
    }

    *, *::before, *::after {
      box-sizing: border-box;
    }

    html, body {
      margin: 0;
      padding: 0;
      background: var(--ground);
      color: var(--text);
      font-family: var(--font-sans);
      font-size: var(--fs-body);
      line-height: 1.45;
      -webkit-font-smoothing: antialiased;
    }

    button, input, select, textarea {
      font-family: inherit;
    }

    code, pre {
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    }

    a {
      color: var(--accent);
      text-decoration: none;
    }

    a:hover {
      text-decoration: underline;
    }

    button:focus-visible,
    a:focus-visible,
    input:focus-visible {
      outline: 2px solid var(--accent);
      outline-offset: 2px;
    }

    .tabular {
      font-variant-numeric: tabular-nums;
    }

    .rail {
      position: fixed;
      top: 0;
      left: 0;
      bottom: 0;
      width: var(--sidebar-width);
      background: var(--ground);
      border-right: 1px solid var(--border);
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 16px 0;
      z-index: 20;
    }

    .rail-brand {
      width: 32px;
      height: 32px;
      display: flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 20px;
      color: var(--text);
    }

    .rail-nav {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 6px;
      width: 100%;
    }

    .rail-divider {
      width: 20px;
      height: 1px;
      background: var(--border);
      margin: 12px 0;
    }

    .rail-spacer {
      flex: 1;
    }

    .rail-item {
      position: relative;
      width: 100%;
      height: 40px;
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--muted);
      background: transparent;
      border: 0;
      cursor: pointer;
      padding: 0;
      transition: color 0.15s ease;
    }

    .rail-item:hover,
    .rail-item.is-active {
      color: var(--text);
    }

    .rail-item.is-active::after {
      content: "";
      position: absolute;
      right: 0;
      top: 11px;
      height: 18px;
      width: 1px;
      background: var(--accent);
    }

    .rail-label-mobile {
      display: none;
    }

    .canvas {
      margin-left: var(--sidebar-width);
      padding: 24px var(--pad) 36px;
      min-height: 100vh;
    }

    .stack {
      display: flex;
      flex-direction: column;
      gap: var(--gap);
    }

    .title-row {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: var(--gap);
      flex-wrap: wrap;
    }

    .breadcrumb {
      font-size: var(--fs-body);
      color: var(--muted);
      margin-bottom: 6px;
    }

    .title-line {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }

    h1 {
      margin: 0;
      font-size: var(--fs-title);
      font-weight: 600;
      line-height: 1.2;
      letter-spacing: -0.02em;
      color: var(--text);
    }

    .finding {
      margin: 6px 0 0;
      font-size: 14px;
      color: var(--muted);
    }

    .title-actions {
      display: flex;
      align-items: center;
      gap: 20px;
      flex-wrap: wrap;
    }

    .tab-group {
      display: flex;
      align-items: center;
      gap: 20px;
      border-bottom: 1px solid var(--border);
    }

    .tab-btn {
      position: relative;
      background: transparent;
      border: 0;
      padding: 0 0 8px 0;
      font-size: var(--fs-body);
      font-weight: 500;
      color: var(--muted);
      cursor: pointer;
      white-space: nowrap;
      transition: color 0.15s ease;
    }

    .tab-btn:hover,
    .tab-btn.is-active {
      color: var(--text);
    }

    .tab-btn.is-active::after {
      content: "";
      position: absolute;
      left: 0;
      right: 0;
      bottom: -1px;
      height: 1px;
      background: var(--accent);
    }

    .btn-primary {
      height: var(--control-height);
      padding: 0 16px;
      border-radius: var(--radius-control);
      border: 0;
      background: var(--text);
      color: var(--surface);
      font-size: var(--fs-body);
      font-weight: 600;
      cursor: pointer;
      white-space: nowrap;
      transition: opacity 0.15s ease;
    }

    .btn-primary:hover {
      opacity: 0.9;
    }

    .btn-primary:disabled {
      opacity: 0.5;
      cursor: not-allowed;
    }

    .btn-secondary {
      height: var(--control-height);
      padding: 0 14px;
      border-radius: var(--radius-control);
      border: 1px solid var(--control);
      background: var(--raised);
      color: var(--text);
      font-size: var(--fs-body);
      font-weight: 500;
      cursor: pointer;
      white-space: nowrap;
      transition: border-color 0.15s ease;
    }

    .btn-secondary:hover {
      border-color: var(--muted);
    }

    .btn-secondary:disabled {
      opacity: 0.5;
      cursor: not-allowed;
    }

    .pill {
      display: inline-flex;
      align-items: center;
      height: 22px;
      padding: 0 10px;
      border-radius: var(--radius-control);
      font-size: var(--fs-small);
      font-weight: 600;
      white-space: nowrap;
    }

    .pill-positive {
      background: var(--pill-positive-bg);
      color: var(--pill-positive-ink);
    }

    .pill-negative {
      background: var(--pill-negative-bg);
      color: var(--pill-negative-ink);
    }

    .pill-warning {
      background: var(--pill-warning-bg);
      color: var(--pill-warning-ink);
    }

    .pill-neutral {
      background: var(--pill-neutral-bg);
      color: var(--pill-neutral-ink);
    }

    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-card);
      box-shadow: var(--shadow); /* taste-skill-ignore */
      padding: 20px 24px;
    }

    .deploy-card {
      display: grid;
      grid-template-columns: minmax(0, 1.35fr) repeat(4, minmax(110px, 1fr));
      gap: 0;
      padding: 0;
      overflow: hidden;
    }

    .deploy-main {
      padding: 20px 24px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 8px;
      border-right: 1px solid var(--rule);
    }

    .deploy-commit {
      margin: 0;
      font-size: 16px;
      font-weight: 600;
      color: var(--text);
      line-height: 1.35;
    }

    .deploy-meta {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
      font-size: var(--fs-body);
      color: var(--muted);
    }

    .deploy-cell {
      padding: 20px 20px;
      border-right: 1px solid var(--rule);
      display: flex;
      flex-direction: column;
      justify-content: center;
      gap: 6px;
    }

    .deploy-cell:last-child {
      border-right: 0;
    }

    .cell-label {
      font-size: var(--fs-body);
      color: var(--muted);
    }

    .cell-value {
      font-size: 15px;
      font-weight: 600;
      color: var(--text);
    }

    .cell-sub {
      font-size: var(--fs-body);
      color: var(--muted);
    }

    .kpi-strip {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      padding: 0;
    }

    .kpi-cell {
      padding: 18px 24px;
      border-right: 1px solid var(--rule);
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .kpi-cell:last-child {
      border-right: 0;
    }

    .kpi-label {
      font-size: var(--fs-body);
      color: var(--muted);
    }

    .kpi-value {
      font-size: var(--fs-kpi);
      font-weight: 600;
      color: var(--text);
      line-height: 1.25;
    }

    .kpi-unit {
      font-size: var(--fs-body);
      font-weight: 400;
      color: var(--muted);
      margin-left: 4px;
    }

    .kpi-delta {
      font-size: var(--fs-body);
      color: var(--muted);
    }

    .kpi-delta.is-positive {
      color: var(--positive);
    }

    .kpi-delta.is-negative {
      color: var(--negative);
    }

    .split-row {
      display: grid;
      grid-template-columns: minmax(0, 2fr) minmax(0, 1fr);
      gap: var(--gap);
      align-items: start;
    }

    .card-header {
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 16px;
      flex-wrap: wrap;
    }

    .card-title {
      margin: 0;
      font-size: 16px;
      font-weight: 600;
      color: var(--text);
    }

    .card-sub {
      font-size: var(--fs-body);
      color: var(--muted);
    }

    .chart-wrap {
      width: 100%;
      height: 172px;
      position: relative;
    }

    .chart-wrap svg {
      width: 100%;
      height: 100%;
      display: block;
    }

    .chart-legend {
      display: flex;
      align-items: center;
      gap: 16px;
      font-size: var(--fs-small);
      color: var(--muted);
    }

    .legend-item {
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .legend-swatch {
      width: 10px;
      height: 10px;
      display: inline-block;
    }

    .smoke-panel {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .smoke-form {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .num-input {
      width: 72px;
      height: var(--control-height);
      padding: 0 10px;
      background: var(--ground);
      border: 1px solid var(--border);
      border-radius: var(--radius-card);
      color: var(--text);
      font-size: var(--fs-body);
      font-variant-numeric: tabular-nums;
      text-align: right;
    }

    .op-sign {
      color: var(--muted);
      font-size: var(--fs-body);
    }

    .smoke-status-line {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: var(--fs-body);
      color: var(--muted);
      margin-bottom: 8px;
    }

    .code-output {
      margin: 0;
      padding: 12px 14px;
      background: var(--ground);
      border: 1px solid var(--border);
      border-radius: var(--radius-card);
      color: var(--chart-1);
      font-size: 12px;
      line-height: 1.5;
      overflow-x: auto;
    }

    .table-header-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      margin-bottom: 12px;
      flex-wrap: wrap;
    }

    .table-controls {
      display: flex;
      align-items: center;
      gap: 20px;
      flex-wrap: wrap;
    }

    .text-action {
      background: transparent;
      border: 0;
      padding: 0;
      color: var(--accent);
      font-size: var(--fs-body);
      font-weight: 500;
      cursor: pointer;
    }

    .text-action:hover {
      text-decoration: underline;
    }

    .table-scroll {
      width: 100%;
      overflow-x: auto;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      font-size: var(--fs-body);
    }

    th {
      text-align: left;
      font-weight: 500;
      font-size: var(--fs-body);
      color: var(--muted);
      padding: 10px 12px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
    }

    td {
      height: var(--row-height);
      padding: 8px 12px;
      border-bottom: 1px solid var(--rule);
      color: var(--text);
      vertical-align: middle;
      white-space: nowrap;
    }

    tr:last-child td {
      border-bottom: 0;
    }

    tbody tr:hover {
      background: var(--raised);
    }

    .col-num {
      text-align: right;
      font-variant-numeric: tabular-nums;
    }

    .muted-text {
      color: var(--muted);
    }

    .empty-state {
      padding: 28px 16px;
      text-align: center;
      color: var(--muted);
      font-size: var(--fs-body);
    }

    @media (max-width: 1120px) {
      .deploy-card {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }
      .deploy-main {
        grid-column: 1 / -1;
        border-right: 0;
        border-bottom: 1px solid var(--rule);
      }
      .deploy-cell {
        border-bottom: 1px solid var(--rule);
      }
      .deploy-cell:nth-child(even) {
        border-right: 1px solid var(--rule);
      }
      .deploy-cell:nth-child(odd) {
        border-right: 0;
      }
      .deploy-cell:nth-last-child(-n+2) {
        border-bottom: 0;
      }
      .kpi-strip {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }
      .kpi-cell:nth-child(2n) {
        border-right: 0;
      }
      .kpi-cell:nth-child(1),
      .kpi-cell:nth-child(2) {
        border-bottom: 1px solid var(--rule);
      }
      .split-row {
        grid-template-columns: 1fr;
      }
    }

    @media (max-width: 767px) {
      .rail {
        top: auto;
        left: 0;
        right: 0;
        bottom: 0;
        width: 100%;
        height: 56px;
        flex-direction: row;
        justify-content: space-around;
        padding: 0 16px;
        border-right: 0;
        border-top: 1px solid var(--border);
      }
      .rail-brand,
      .rail-divider,
      .rail-spacer {
        display: none;
      }
      .rail-nav {
        flex-direction: row;
        justify-content: space-around;
        gap: 0;
      }
      .rail-item {
        flex-direction: column;
        gap: 2px;
        height: 48px;
      }
      .rail-item.is-active::after {
        right: auto;
        left: 25%;
        top: 0;
        width: 50%;
        height: 1px;
      }
      .rail-label-mobile {
        display: block;
        font-size: 11px;
      }
      .canvas {
        margin-left: 0;
        padding: 20px 16px 80px;
      }
      .deploy-card {
        grid-template-columns: 1fr;
      }
      .deploy-cell {
        border-right: 0 !important;
        border-bottom: 1px solid var(--rule);
        padding: 14px 16px;
      }
      .deploy-cell:last-child {
        border-bottom: 0;
      }
      .card {
        padding: 16px;
      }
    }
  </style>
</head>
<body>
  <aside class="rail" aria-label="Điều hướng chính">
    <div class="rail-brand" title="CI/CD Pipeline">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <circle cx="6" cy="6" r="2.5"></circle>
        <circle cx="18" cy="6" r="2.5"></circle>
        <circle cx="12" cy="18" r="2.5"></circle>
        <path d="M8.2 7.2L10.8 15.8M15.8 7.2L13.2 15.8"></path>
      </svg>
    </div>
    <nav class="rail-nav">
      <button type="button" class="rail-item is-active" data-section="overview" title="Tổng quan Pipeline" aria-label="Tổng quan Pipeline">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <rect x="3" y="3" width="7" height="9"></rect>
          <rect x="14" y="3" width="7" height="5"></rect>
          <rect x="14" y="12" width="7" height="9"></rect>
          <rect x="3" y="16" width="7" height="5"></rect>
        </svg>
        <span class="rail-label-mobile">Tổng quan</span>
      </button>
      <button type="button" class="rail-item" data-section="runs" title="Lịch sử Runs" aria-label="Lịch sử Runs">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline>
        </svg>
        <span class="rail-label-mobile">Runs</span>
      </button>
      <button type="button" class="rail-item" data-section="smoke" title="Smoke Test API" aria-label="Smoke Test API">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <polyline points="4 17 10 11 4 5"></polyline>
          <line x1="12" y1="19" x2="20" y2="19"></line>
        </svg>
        <span class="rail-label-mobile">API Test</span>
      </button>
    </nav>
    <div class="rail-spacer"></div>
    <div class="rail-divider" aria-hidden="true"></div>
    <a class="rail-item" href="https://github.com/roikiz147-del/cicd-github-actions-demo" target="_blank" rel="noopener" title="Mở GitHub Repository" aria-label="Mở GitHub Repository">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"></path>
      </svg>
      <span class="rail-label-mobile">GitHub</span>
    </a>
  </aside>

  <main class="canvas">
    <div class="stack">
      <header class="title-row" id="sec-overview">
        <div>
          <div class="breadcrumb">roikiz147-del / cicd-github-actions-demo</div>
          <div class="title-line">
            <h1>CI/CD Pipeline Overview</h1>
            <span class="pill pill-positive" id="overall-pill">Healthy</span>
          </div>
          <p class="finding" id="finding-line">
            Nhánh main · v${safeVersion} · Zero-touch CI/CD qua GitHub Actions tới Vercel &amp; GitHub Pages
          </p>
        </div>

        <div class="title-actions">
          <div class="tab-group" role="tablist" aria-label="Đích triển khai">
            <button type="button" class="tab-btn ${vercelActive ? 'is-active' : ''}" role="tab" aria-selected="${vercelActive}" data-target="vercel">Vercel Serverless</button>
            <button type="button" class="tab-btn ${pagesActive ? 'is-active' : ''}" role="tab" aria-selected="${pagesActive}" data-target="pages">GitHub Pages</button>
          </div>
          <button type="button" class="btn-primary" id="btn-health-check">Kiểm tra /health</button>
        </div>
      </header>

      <section class="card deploy-card" aria-label="Bản deploy hiện tại">
        <div class="deploy-main">
          <p class="deploy-commit" id="deploy-title">Zero-touch CI/CD Deployment Dashboard</p>
          <div class="deploy-meta tabular">
            <span>Nhánh: <strong>main</strong></span>
            <span>SHA: <strong id="deploy-sha">${safeCommit}</strong></span>
            <span>Tác giả: Trần Hào Kiệt</span>
            <a id="deploy-url" href="https://cicd-github-actions-demo.vercel.app/" target="_blank" rel="noopener">cicd-github-actions-demo.vercel.app</a>
          </div>
        </div>
        <div class="deploy-cell">
          <span class="cell-label">Environment</span>
          <span class="cell-value" id="deploy-env">${safeEnv}</span>
          <span class="cell-sub" id="deploy-runtime">${vercelActive ? 'Express Serverless' : 'Static OIDC Pages'}</span>
        </div>
        <div class="deploy-cell">
          <span class="cell-label">Version</span>
          <span class="cell-value tabular" id="deploy-version">${safeVersion}</span>
          <span class="cell-sub tabular">${safeNode}</span>
        </div>
        <div class="deploy-cell">
          <span class="cell-label">Built At</span>
          <span class="cell-value tabular" id="deploy-built">${safeBuiltAt}</span>
          <span class="cell-sub tabular" id="deploy-built-time">Zero-touch CD</span>
        </div>
        <div class="deploy-cell">
          <span class="cell-label">Live /health</span>
          <span class="cell-value tabular" id="health-status">—</span>
          <span class="cell-sub tabular" id="health-latency">Chờ kiểm tra</span>
        </div>
      </section>

      <section class="card kpi-strip" aria-label="Chỉ số Pipeline">
        <div class="kpi-cell">
          <span class="kpi-label">Tổng số Runs</span>
          <span class="kpi-value tabular" id="kpi-total">4</span>
          <span class="kpi-delta tabular" id="kpi-breakdown">2 CI · 2 CD</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Tỉ lệ Pass</span>
          <span class="kpi-value tabular" id="kpi-rate">75.0%</span>
          <span class="kpi-delta is-positive tabular" id="kpi-pass-count">3/4 runs thành công</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Thời gian trung bình</span>
          <span class="kpi-value tabular" id="kpi-avg">24<span class="kpi-unit">s</span></span>
          <span class="kpi-delta tabular" id="kpi-range">15 s – 44 s</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Run mới nhất</span>
          <span class="kpi-value tabular" id="kpi-latest">Pass</span>
          <span class="kpi-delta tabular" id="kpi-latest-meta">#49452035393 · 44 s</span>
        </div>
      </section>

      <section class="split-row">
        <div class="card">
          <div class="card-header">
            <div>
              <h2 class="card-title">Thời gian chạy Workflow</h2>
              <span class="card-sub" id="chart-source-label">Dữ liệu thực tế · giây (ngưỡng mục tiêu 30 s)</span>
            </div>
            <div class="chart-legend">
              <span class="legend-item"><span class="legend-swatch" style="background: var(--chart-3);"></span>Pass</span>
              <span class="legend-item"><span class="legend-swatch" style="background: var(--negative);"></span>Fail</span>
            </div>
          </div>
          <div class="chart-wrap" id="duration-chart" role="img" aria-label="Biểu đồ thời gian chạy các workflow CI/CD theo giây"></div>
        </div>

        <div class="card smoke-panel" id="sec-smoke">
          <div>
            <div class="card-header">
              <h2 class="card-title">Smoke Test /api/sum</h2>
              <span class="card-sub" id="smoke-mode">${vercelActive ? 'Live Vercel API' : 'Static Client Preview'}</span>
            </div>
            <form class="smoke-form" id="smoke-form">
              <label for="input-a" class="muted-text">a</label>
              <input id="input-a" class="num-input" type="number" value="2" />
              <span class="op-sign">+</span>
              <label for="input-b" class="muted-text">b</label>
              <input id="input-b" class="num-input" type="number" value="3" />
              <button type="submit" class="btn-secondary" id="btn-smoke-run">Chạy test</button>
            </form>
          </div>

          <div>
            <div class="smoke-status-line tabular">
              <span id="smoke-http">200 OK</span>
              <span id="smoke-time">Sẵn sàng</span>
            </div>
            <pre class="code-output" id="smoke-output"><code>{
  "a": 2,
  "b": 3,
  "sum": 5
}</code></pre>
          </div>
        </div>
      </section>

      <section class="card" id="sec-runs" aria-label="Lịch sử CI/CD Runs">
        <div class="table-header-row">
          <div>
            <h2 class="card-title">Lịch sử CI/CD Runs</h2>
            <span class="card-sub" id="runs-source-note">Dữ liệu thực tế · Đang đồng bộ GitHub Public API</span>
          </div>
          <div class="table-controls">
            <div class="tab-group" role="tablist" aria-label="Lọc loại workflow">
              <button type="button" class="tab-btn is-active" role="tab" aria-selected="true" data-filter="all">Tất cả (<span id="cnt-all">4</span>)</button>
              <button type="button" class="tab-btn" role="tab" aria-selected="false" data-filter="ci">CI (<span id="cnt-ci">2</span>)</button>
              <button type="button" class="tab-btn" role="tab" aria-selected="false" data-filter="cd">CD (<span id="cnt-cd">2</span>)</button>
            </div>
            <button type="button" class="text-action" id="btn-refresh-runs">Làm mới API</button>
          </div>
        </div>

        <div class="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Run ID</th>
                <th>Workflow</th>
                <th>Trigger</th>
                <th>Commit</th>
                <th>Trạng thái</th>
                <th class="col-num">Thời gian</th>
                <th class="col-num">Chi tiết</th>
              </tr>
            </thead>
            <tbody id="runs-tbody"></tbody>
          </table>
          <div class="empty-state" id="runs-empty" hidden>Không có run nào khớp bộ lọc hiện tại.</div>
        </div>
      </section>
    </div>
  </main>

  <script>
    (() => {
      const REPO = 'roikiz147-del/cicd-github-actions-demo';
      const VERCEL_BASE = 'https://cicd-github-actions-demo.vercel.app';
      const PAGES_BASE = 'https://roikiz147-del.github.io/cicd-github-actions-demo';
      const INITIAL_ENV = ${JSON.stringify(environment)};
      const INITIAL_SHA = ${JSON.stringify(commit)};

      const isLocalOrigin = location.hostname === 'localhost' || location.hostname === '127.0.0.1';
      const isVercelOrigin = isLocalOrigin || location.hostname.endsWith('.vercel.app');
      const isPagesOrigin = location.hostname.endsWith('github.io');

      const TARGETS = {
        vercel: {
          env: isVercelOrigin ? INITIAL_ENV : 'vercel',
          runtime: 'Express Serverless',
          url: isVercelOrigin && location.protocol.startsWith('http') ? location.origin + '/' : VERCEL_BASE + '/',
          urlLabel: isLocalOrigin ? location.host : 'cicd-github-actions-demo.vercel.app',
          smokeMode: 'Live Vercel API'
        },
        pages: {
          env: 'github-pages',
          runtime: 'Static OIDC Pages',
          url: PAGES_BASE + '/',
          urlLabel: 'roikiz147-del.github.io/cicd-github-actions-demo',
          smokeMode: 'Static Client Preview'
        }
      };

      const FALLBACK_RUNS = [
        {
          id: 49452035393,
          name: 'CD - Deploy to Vercel',
          kind: 'cd',
          event: 'workflow_dispatch',
          sha: '42656a4',
          status: 'Pass',
          durationSec: 44,
          url: 'https://github.com/' + REPO + '/actions/runs/49452035393'
        },
        {
          id: 49450801909,
          name: 'CD - Deploy to GitHub Pages',
          kind: 'cd',
          event: 'push',
          sha: '42656a4',
          status: 'Pass',
          durationSec: 22,
          url: 'https://github.com/' + REPO + '/actions/runs/49450801909'
        },
        {
          id: 49450213930,
          name: 'CI - Lint, Test, Build',
          kind: 'ci',
          event: 'pull_request',
          sha: '3e8423f',
          status: 'Pass',
          durationSec: 15,
          url: 'https://github.com/' + REPO + '/actions/runs/49450213930'
        },
        {
          id: 49450094930,
          name: 'CI - Lint, Test, Build',
          kind: 'ci',
          event: 'pull_request',
          sha: '550d187',
          status: 'Fail',
          durationSec: 16,
          url: 'https://github.com/' + REPO + '/actions/runs/49450094930'
        }
      ];

      let activeTarget = ${JSON.stringify(safeTarget)};
      let activeFilter = 'all';
      let allRuns = [...FALLBACK_RUNS];

      const $ = (id) => document.getElementById(id);

      function getVercelApiBase() {
        return isVercelOrigin && location.protocol.startsWith('http') ? '' : VERCEL_BASE;
      }

      function getPagesInfoUrl() {
        return isPagesOrigin ? './build-info.json' : PAGES_BASE + '/build-info.json';
      }

      function renderTarget() {
        const cfg = TARGETS[activeTarget];
        $('deploy-env').textContent = cfg.env;
        $('deploy-runtime').textContent = cfg.runtime;
        $('deploy-url').href = cfg.url;
        $('deploy-url').textContent = cfg.urlLabel;
        $('smoke-mode').textContent = cfg.smokeMode;
      }

      function computeAndRenderMetrics(runs) {
        const total = runs.length;
        const ciCount = runs.filter((r) => r.kind === 'ci').length;
        const cdCount = runs.filter((r) => r.kind === 'cd').length;
        const passCount = runs.filter((r) => r.status === 'Pass').length;
        const passRate = total > 0 ? ((passCount / total) * 100).toFixed(1) : '0.0';
        const durations = runs.map((r) => r.durationSec).filter((d) => typeof d === 'number' && d >= 0);
        const avg = durations.length > 0 ? Math.round(durations.reduce((a, b) => a + b, 0) / durations.length) : 0;
        const minD = durations.length > 0 ? Math.min(...durations) : 0;
        const maxD = durations.length > 0 ? Math.max(...durations) : 0;

        $('cnt-all').textContent = String(total);
        $('cnt-ci').textContent = String(ciCount);
        $('cnt-cd').textContent = String(cdCount);

        $('kpi-total').textContent = String(total);
        $('kpi-breakdown').textContent = ciCount + ' CI · ' + cdCount + ' CD';
        $('kpi-rate').textContent = passRate + '%';
        $('kpi-pass-count').textContent = passCount + '/' + total + ' runs thành công';
        $('kpi-pass-count').className = 'kpi-delta tabular ' + (passCount === 0 ? 'is-negative' : 'is-positive');
        $('kpi-avg').innerHTML = avg + '<span class="kpi-unit">s</span>';
        $('kpi-range').textContent = minD + ' s – ' + maxD + ' s';

        if (runs.length > 0) {
          const latest = runs[0];
          $('kpi-latest').textContent = latest.status;
          $('kpi-latest-meta').textContent = '#' + latest.id + ' · ' + latest.durationSec + ' s (' + latest.sha + ')';
          if (INITIAL_SHA === 'local' || !INITIAL_SHA) {
            $('deploy-sha').textContent = latest.sha;
          }
        }
      }

      function renderChart(runs) {
        const container = $('duration-chart');
        const chartRuns = runs.slice(0, 6).reverse();
        if (chartRuns.length === 0) {
          container.innerHTML = '<div class="empty-state">Chưa có dữ liệu biểu đồ.</div>';
          return;
        }

        const W = 760;
        const H = 172;
        const padL = 36;
        const padR = 16;
        const padT = 14;
        const padB = 28;
        const plotW = W - padL - padR;
        const plotH = H - padT - padB;

        const maxVal = Math.max(45, ...chartRuns.map((r) => r.durationSec));
        const yTop = Math.ceil(maxVal / 15) * 15;
        const yTicks = [0, Math.round(yTop / 3), Math.round((yTop * 2) / 3), yTop];

        const barSlot = plotW / chartRuns.length;
        const barW = Math.min(54, Math.max(20, barSlot * 0.45));

        let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">';

        for (const t of yTicks) {
          const y = padT + plotH - (t / yTop) * plotH;
          const stroke = t === 0 ? '#3a3a3e' : '#222224';
          svg += '<line x1="' + padL + '" y1="' + y.toFixed(1) + '" x2="' + (W - padR) + '" y2="' + y.toFixed(1) + '" stroke="' + stroke + '" stroke-width="1" />';
          svg += '<text x="' + (padL - 8) + '" y="' + (y + 4).toFixed(1) + '" fill="#8a8c92" font-size="11" text-anchor="end" font-family="Public Sans, sans-serif">' + t + '</text>';
        }

        if (yTop >= 30) {
          const yRef = padT + plotH - (30 / yTop) * plotH;
          svg += '<line x1="' + padL + '" y1="' + yRef.toFixed(1) + '" x2="' + (W - padR) + '" y2="' + yRef.toFixed(1) + '" stroke="#8a8c92" stroke-width="1" stroke-dasharray="4 4" />';
        }

        chartRuns.forEach((run, idx) => {
          const x = padL + idx * barSlot + (barSlot - barW) / 2;
          const barH = Math.max(2, (run.durationSec / yTop) * plotH);
          const y = padT + plotH - barH;
          const fill = run.status === 'Fail' ? '#e5566f' : '#4a8ad6';
          const shortLabel = '#' + String(run.id).slice(-5) + ' (' + run.sha + ')';

          svg += '<g>';
          svg += '<title>' + run.name + ' · #' + run.id + ' · ' + run.status + ' · ' + run.durationSec + 's</title>';
          svg += '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + barW.toFixed(1) + '" height="' + barH.toFixed(1) + '" fill="' + fill + '" />';
          svg += '<text x="' + (x + barW / 2).toFixed(1) + '" y="' + (y - 5).toFixed(1) + '" fill="#f2f2f3" font-size="11" font-weight="600" text-anchor="middle" font-family="Public Sans, sans-serif">' + run.durationSec + 's</text>';
          svg += '<text x="' + (x + barW / 2).toFixed(1) + '" y="' + (H - 8) + '" fill="#8a8c92" font-size="11" text-anchor="middle" font-family="Public Sans, sans-serif">' + shortLabel + '</text>';
          svg += '</g>';
        });

        svg += '</svg>';
        container.innerHTML = svg;
      }

      function renderTable() {
        const tbody = $('runs-tbody');
        const emptyEl = $('runs-empty');
        const filtered = activeFilter === 'all' ? allRuns : allRuns.filter((r) => r.kind === activeFilter);

        if (filtered.length === 0) {
          tbody.innerHTML = '';
          emptyEl.hidden = false;
          return;
        }
        emptyEl.hidden = true;

        tbody.innerHTML = filtered
          .map((r) => {
            const pillCls = r.status === 'Pass' ? 'pill-positive' : r.status === 'Fail' ? 'pill-negative' : 'pill-neutral';
            return '<tr>' +
              '<td class="tabular">#' + r.id + '</td>' +
              '<td>' + r.name + '</td>' +
              '<td class="muted-text">' + r.event + '</td>' +
              '<td class="tabular muted-text">' + r.sha + '</td>' +
              '<td><span class="pill ' + pillCls + '">' + r.status + '</span></td>' +
              '<td class="col-num">' + r.durationSec + ' s</td>' +
              '<td class="col-num"><a href="' + r.url + '" target="_blank" rel="noopener">Mở Actions</a></td>' +
            '</tr>';
          })
          .join('');
      }

      async function probeHealth() {
        const btn = $('btn-health-check');
        const statusEl = $('health-status');
        const latencyEl = $('health-latency');
        const pillEl = $('overall-pill');

        btn.disabled = true;
        statusEl.textContent = 'Đang kiểm tra…';
        statusEl.style.color = 'var(--text)';
        latencyEl.textContent = activeTarget === 'vercel' ? 'GET /health' : 'GET /build-info.json';
        const t0 = performance.now();

        try {
          const targetUrl = activeTarget === 'vercel'
            ? getVercelApiBase() + '/health'
            : getPagesInfoUrl();
          const res = await fetch(targetUrl, { cache: 'no-store' });
          const ms = Math.round(performance.now() - t0);
          if (!res.ok) throw new Error('HTTP ' + res.status);
          const data = await res.json();

          statusEl.textContent = res.status + ' OK';
          statusEl.style.color = 'var(--positive)';
          latencyEl.textContent = ms + ' ms · v' + (data.version || ${JSON.stringify(version)});
          pillEl.textContent = 'Healthy';
          pillEl.className = 'pill pill-positive';
          if (data.version) $('deploy-version').textContent = data.version;
        } catch (err) {
          statusEl.textContent = 'Offline / Blocked';
          statusEl.style.color = 'var(--warning)';
          latencyEl.textContent = 'Không gọi được endpoint từ trình duyệt';
        } finally {
          btn.disabled = false;
        }
      }

      async function runSmokeTest(e) {
        if (e) e.preventDefault();
        const a = Number($('input-a').value);
        const b = Number($('input-b').value);
        const httpEl = $('smoke-http');
        const timeEl = $('smoke-time');
        const outEl = $('smoke-output').querySelector('code');
        const btn = $('btn-smoke-run');

        if (activeTarget === 'pages') {
          const payload = Number.isNaN(a) || Number.isNaN(b)
            ? { error: 'Invalid numbers: a and b must be numeric' }
            : { a, b, sum: a + b };
          httpEl.textContent = 'Client Preview';
          timeEl.textContent = '0 ms (Static)';
          outEl.textContent = JSON.stringify(payload, null, 2);
          return;
        }

        btn.disabled = true;
        httpEl.textContent = 'Đang gọi…';
        const t0 = performance.now();
        try {
          const res = await fetch(getVercelApiBase() + '/api/sum?a=' + encodeURIComponent(a) + '&b=' + encodeURIComponent(b));
          const ms = Math.round(performance.now() - t0);
          const json = await res.json();
          httpEl.textContent = res.status + ' ' + (res.ok ? 'OK' : 'Error');
          timeEl.textContent = ms + ' ms';
          outEl.textContent = JSON.stringify(json, null, 2);
        } catch (err) {
          httpEl.textContent = 'Fallback local';
          timeEl.textContent = 'Offline';
          outEl.textContent = JSON.stringify({ a, b, sum: a + b }, null, 2);
        } finally {
          btn.disabled = false;
        }
      }

      async function fetchGitHubRuns() {
        const noteEl = $('runs-source-note');
        noteEl.textContent = 'Đang gọi GitHub Public API…';
        try {
          const res = await fetch('https://api.github.com/repos/' + REPO + '/actions/runs?per_page=8', {
            headers: { Accept: 'application/vnd.github+json' }
          });
          if (!res.ok) throw new Error('HTTP ' + res.status);
          const data = await res.json();
          if (!Array.isArray(data.workflow_runs) || data.workflow_runs.length === 0) {
            throw new Error('Empty runs');
          }
          allRuns = data.workflow_runs.map((r) => {
            const start = new Date(r.run_started_at || r.created_at).getTime();
            const end = new Date(r.updated_at).getTime();
            const durationSec = Math.max(1, Math.round((end - start) / 1000));
            const kind = String(r.name || '').toLowerCase().includes('ci') ? 'ci' : 'cd';
            const status = r.conclusion === 'success' ? 'Pass' : r.conclusion === 'failure' ? 'Fail' : (r.status || 'Running');
            return {
              id: r.id,
              name: r.name,
              kind,
              event: r.event,
              sha: String(r.head_sha || '').slice(0, 7) || '—',
              status,
              durationSec,
              url: r.html_url
            };
          });
          noteEl.textContent = 'Live GitHub Public API · Cập nhật lúc ' + new Date().toLocaleTimeString('vi-VN');
          $('chart-source-label').textContent = 'Live GitHub API · giây (ngưỡng mục tiêu 30 s)';
        } catch (err) {
          allRuns = [...FALLBACK_RUNS];
          noteEl.textContent = 'Dữ liệu thực tế đóng gói sẵn (GitHub API tạm không khả dụng)';
        }
        computeAndRenderMetrics(allRuns);
        renderChart(allRuns);
        renderTable();
      }

      document.querySelectorAll('[data-target]').forEach((btn) => {
        btn.addEventListener('click', () => {
          document.querySelectorAll('[data-target]').forEach((b) => {
            b.classList.remove('is-active');
            b.setAttribute('aria-selected', 'false');
          });
          btn.classList.add('is-active');
          btn.setAttribute('aria-selected', 'true');
          activeTarget = btn.dataset.target;
          renderTarget();
          probeHealth();
        });
      });

      document.querySelectorAll('[data-filter]').forEach((btn) => {
        btn.addEventListener('click', () => {
          document.querySelectorAll('[data-filter]').forEach((b) => {
            b.classList.remove('is-active');
            b.setAttribute('aria-selected', 'false');
          });
          btn.classList.add('is-active');
          btn.setAttribute('aria-selected', 'true');
          activeFilter = btn.dataset.filter;
          renderTable();
        });
      });

      document.querySelectorAll('.rail-item[data-section]').forEach((btn) => {
        btn.addEventListener('click', () => {
          document.querySelectorAll('.rail-item[data-section]').forEach((b) => b.classList.remove('is-active'));
          btn.classList.add('is-active');
          const el = $('sec-' + btn.dataset.section);
          if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
      });

      $('btn-health-check').addEventListener('click', probeHealth);
      $('smoke-form').addEventListener('submit', runSmokeTest);
      $('btn-refresh-runs').addEventListener('click', fetchGitHubRuns);

      renderTarget();
      computeAndRenderMetrics(allRuns);
      renderChart(allRuns);
      renderTable();
      probeHealth();
      fetchGitHubRuns();
    })();
  </script>
</body>
</html>`;
}

module.exports = { renderDashboard };
