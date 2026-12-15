const fs = require('fs');
const path = require('path');

const rootDir = path.resolve(__dirname, '..');
const distDir = path.join(rootDir, 'dist');
const pagesDir = path.join(distDir, 'pages');

fs.rmSync(distDir, { recursive: true, force: true });
fs.mkdirSync(distDir, { recursive: true });
fs.mkdirSync(pagesDir, { recursive: true });

const filesToCopy = ['package.json', 'package-lock.json'];
for (const file of filesToCopy) {
  const srcPath = path.join(rootDir, file);
  if (fs.existsSync(srcPath)) {
    fs.copyFileSync(srcPath, path.join(distDir, file));
  }
}

fs.cpSync(path.join(rootDir, 'src'), path.join(distDir, 'src'), { recursive: true });

const appVersion = process.env.APP_VERSION || '1.1.0';
const buildMeta = {
  version: appVersion,
  builtAt: new Date().toISOString(),
  commit: process.env.GITHUB_SHA || 'local',
  nodeVersion: process.version
};

fs.writeFileSync(path.join(distDir, 'build-info.json'), JSON.stringify(buildMeta, null, 2));
fs.writeFileSync(path.join(pagesDir, 'build-info.json'), JSON.stringify(buildMeta, null, 2));

const pagesHtml = `<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CI/CD GitHub Actions Demo — GitHub Pages</title>
  <style>
    body { font-family: system-ui, -apple-system, sans-serif; max-width: 720px; margin: 48px auto; padding: 0 16px; background: #0f172a; color: #e2e8f0; }
    .card { background: #1e293b; border-radius: 12px; padding: 24px; border: 1px solid #334155; margin-bottom: 20px; }
    .badge { display: inline-block; padding: 4px 10px; border-radius: 999px; background: #10b981; color: #022c22; font-weight: 700; font-size: 12px; letter-spacing: 0.03em; }
    code { background: #0f172a; padding: 2px 6px; border-radius: 4px; color: #38bdf8; word-break: break-all; }
    a { color: #38bdf8; }
    input { background: #0f172a; color: #e2e8f0; border: 1px solid #334155; border-radius: 6px; padding: 6px 10px; width: 80px; }
    button { background: #38bdf8; color: #0f172a; border: 0; border-radius: 6px; padding: 7px 14px; font-weight: 600; cursor: pointer; }
  </style>
</head>
<body>
  <div class="card">
    <span class="badge">DEPLOYED ZERO-TOUCH · GITHUB PAGES</span>
    <h1>CI/CD GitHub Actions Demo</h1>
    <p>Version: <code>${buildMeta.version}</code></p>
    <p>Commit SHA: <code>${buildMeta.commit}</code></p>
    <p>Built At: <code>${buildMeta.builtAt}</code></p>
    <p>Node Version: <code>${buildMeta.nodeVersion}</code></p>
    <p>Build metadata: <a href="./build-info.json">./build-info.json</a></p>
  </div>

  <div class="card">
    <h2>Preview: <code>/api/sum</code></h2>
    <p>Static preview trên GitHub Pages (backend Express đầy đủ chạy trên Vercel):</p>
    <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
      <input id="a" type="number" value="2" />
      <span>+</span>
      <input id="b" type="number" value="3" />
      <button onclick="calc()">Tính</button>
      <code id="out">{"a":2,"b":3,"sum":5}</code>
    </div>
  </div>

  <script>
    function calc() {
      const a = Number(document.getElementById('a').value);
      const b = Number(document.getElementById('b').value);
      document.getElementById('out').textContent = JSON.stringify({ a, b, sum: a + b });
    }
  </script>
</body>
</html>`;

fs.writeFileSync(path.join(pagesDir, 'index.html'), pagesHtml);

console.log('Build completed -> dist/ and dist/pages/');
