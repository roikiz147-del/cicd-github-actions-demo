const fs = require('fs');
const path = require('path');
const { renderDashboard } = require('../src/dashboard');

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

const appVersion = process.env.APP_VERSION || '1.2.0';
const buildMeta = {
  version: appVersion,
  builtAt: new Date().toISOString(),
  commit: process.env.GITHUB_SHA || 'local',
  nodeVersion: process.version
};

fs.writeFileSync(path.join(distDir, 'build-info.json'), JSON.stringify(buildMeta, null, 2));
fs.writeFileSync(path.join(pagesDir, 'build-info.json'), JSON.stringify(buildMeta, null, 2));

const pagesHtml = renderDashboard({
  defaultTarget: 'pages',
  version: appVersion,
  environment: 'github-pages',
  commit: String(buildMeta.commit).slice(0, 7),
  builtAt: buildMeta.builtAt.slice(0, 10),
  nodeVersion: buildMeta.nodeVersion
});

fs.writeFileSync(path.join(pagesDir, 'index.html'), pagesHtml);

console.log('Build completed -> dist/ and dist/pages/');
