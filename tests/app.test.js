const { describe, it, before, after } = require('node:test');
const assert = require('node:assert/strict');
const http = require('node:http');
const app = require('../src/app');

describe('CI/CD Demo App API', () => {
  let server;
  let baseUrl;

  before(async () => {
    await new Promise((resolve) => {
      server = http.createServer(app);
      server.listen(0, '127.0.0.1', () => {
        const { port } = server.address();
        baseUrl = `http://127.0.0.1:${port}`;
        resolve();
      });
    });
  });

  after(async () => {
    await new Promise((resolve) => server.close(resolve));
  });

  it('GET / returns 200 HTML page', async () => {
    const res = await fetch(`${baseUrl}/`);
    assert.equal(res.status, 200);
    const text = await res.text();
    assert.match(text, /CI\/CD GitHub Actions Demo/);
  });

  it('GET /health returns ok status JSON', async () => {
    const res = await fetch(`${baseUrl}/health`);
    assert.equal(res.status, 200);
    const body = await res.json();
    assert.equal(body.status, 'ok');
    assert.ok(body.timestamp);
  });

  it('GET /api/sum?a=2&b=3 returns 5', async () => {
    const res = await fetch(`${baseUrl}/api/sum?a=2&b=3`);
    assert.equal(res.status, 200);
    const body = await res.json();
    assert.equal(body.sum, 6);
  });

  it('GET /api/sum with invalid input returns 400', async () => {
    const res = await fetch(`${baseUrl}/api/sum?a=abc&b=3`);
    assert.equal(res.status, 400);
    const body = await res.json();
    assert.ok(body.error);
  });
});
