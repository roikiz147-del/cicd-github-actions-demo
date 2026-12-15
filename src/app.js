const express = require('express');
const { renderDashboard } = require('./dashboard');

const app = express();
app.use(express.json());

const APP_VERSION = process.env.APP_VERSION || '1.2.0';
const CLOUD_PROVIDER = process.env.CLOUD_PROVIDER || (process.env.VERCEL ? 'vercel' : 'local');
const COMMIT_SHA = (process.env.VERCEL_GIT_COMMIT_SHA || process.env.GITHUB_SHA || 'local').slice(0, 7);
const BUILT_AT = new Date().toISOString().slice(0, 10);

// Allow cross-origin health & smoke-test checks from GitHub Pages
app.use(['/health', '/api/sum'], (req, res, next) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  next();
});

// Shared data-terminal dashboard
app.get('/', (req, res) => {
  res.status(200).send(renderDashboard({
    defaultTarget: 'vercel',
    version: APP_VERSION,
    environment: CLOUD_PROVIDER,
    commit: COMMIT_SHA,
    builtAt: BUILT_AT,
    nodeVersion: process.version
  }));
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
