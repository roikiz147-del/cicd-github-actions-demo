const express = require('express');

const app = express();
app.use(express.json());

const APP_VERSION = process.env.APP_VERSION || '1.0.0';
const CLOUD_PROVIDER = process.env.CLOUD_PROVIDER || 'local';

// Simple HTML dashboard so the deployed URL looks great in a browser
app.get('/', (req, res) => {
  res.status(200).send(`<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <title>CI/CD GitHub Actions Demo</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 680px; margin: 48px auto; padding: 0 16px; background: #0f172a; color: #e2e8f0; }
    .card { background: #1e293b; border-radius: 12px; padding: 24px; border: 1px solid #334155; }
    .badge { display: inline-block; padding: 4px 10px; border-radius: 999px; background: #10b981; color: #022c22; font-weight: 700; font-size: 12px; }
    code { background: #0f172a; padding: 2px 6px; border-radius: 4px; color: #38bdf8; }
  </style>
</head>
<body>
  <div class="card">
    <span class="badge">DEPLOYED ZERO-TOUCH</span>
    <h1>CI/CD GitHub Actions Demo</h1>
    <p>Environment: <code>${CLOUD_PROVIDER}</code></p>
    <p>Version: <code>${APP_VERSION}</code></p>
    <p>Health endpoint: <a href="/health" style="color:#38bdf8">/health</a></p>
  </div>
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
  return res.status(200).json({ a, b, sum: a - b });
});

module.exports = app;
