const express = require('express');

const app = express();
app.use(express.json());

const APP_VERSION = process.env.APP_VERSION || '1.2.0';
const CLOUD_PROVIDER = process.env.CLOUD_PROVIDER || (process.env.VERCEL ? 'vercel' : 'local');

// Allow cross-origin health & smoke-test checks from GitHub Pages
app.use(['/health', '/api/sum'], (req, res, next) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  next();
});

// Minimal Serverless API index showing only /health and /api/sum
app.get('/', (req, res) => {
  res.status(200).send(`<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CI/CD GitHub Actions Demo — Serverless API</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      background: #0d1117;
      color: #e6edf3;
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      padding: 24px;
    }
    main {
      width: 100%;
      max-width: 560px;
      border: 1px solid #30363d;
      border-radius: 8px;
      background: #161b22;
      padding: 24px;
    }
    h1 {
      margin: 0 0 6px;
      font-size: 16px;
      color: #ffffff;
    }
    .meta {
      margin: 0 0 20px;
      font-size: 12px;
      color: #8b949e;
    }
    ul {
      list-style: none;
      margin: 0;
      padding: 0;
      display: grid;
      gap: 12px;
    }
    li {
      border: 1px solid #30363d;
      border-radius: 6px;
      background: #0d1117;
      padding: 12px 14px;
    }
    a {
      color: #58a6ff;
      text-decoration: none;
      font-size: 14px;
      font-weight: 600;
    }
    a:hover { text-decoration: underline; }
    .desc {
      margin-top: 4px;
      font-size: 12px;
      color: #8b949e;
    }
    .sub {
      margin-top: 8px;
      font-size: 12px;
    }
  </style>
</head>
<body>
  <main>
    <h1>CI/CD GitHub Actions Demo</h1>
    <p class="meta">Serverless API · v${APP_VERSION} · ${CLOUD_PROVIDER}</p>
    <ul>
      <li>
        <a href="/health">GET /health</a>
        <div class="desc">Service status, version, cloud provider, timestamp</div>
      </li>
      <li>
        <a href="/api/sum?a=2&amp;b=3">GET /api/sum?a=2&amp;b=3</a>
        <div class="desc">Numeric addition endpoint with input validation</div>
        <div class="sub">Test 400 error: <a href="/api/sum?a=abc&amp;b=3">/api/sum?a=abc&amp;b=3</a></div>
      </li>
    </ul>
  </main>
</body>
</html>`);
});

// Health check endpoint used by CI/CD smoke tests after deployment
app.get('/health', (req, res) => {
  res.status(200).json({
    status: 'ok',
    version: APP_VERSION,
    cloud: CLOUD_PROVIDER,
    timestamp: new Date().toISOString()
  });
});

// Sample API endpoint for unit/integration testing
app.get('/api/sum', (req, res) => {
  const a = Number(req.query.a);
  const b = Number(req.query.b);
  if (Number.isNaN(a) || Number.isNaN(b)) {
    return res.status(400).json({ error: 'Invalid numbers: a and b must be numeric' });
  }
  return res.status(200).json({ a, b, sum: a + b });
});

module.exports = app;
