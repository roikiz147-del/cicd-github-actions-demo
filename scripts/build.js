const fs = require('fs');
const path = require('path');

const rootDir = path.resolve(__dirname, '..');
const distDir = path.join(rootDir, 'dist');

fs.rmSync(distDir, { recursive: true, force: true });
fs.mkdirSync(distDir, { recursive: true });

const filesToCopy = ['package.json', 'package-lock.json'];
for (const file of filesToCopy) {
  const srcPath = path.join(rootDir, file);
  if (fs.existsSync(srcPath)) {
    fs.copyFileSync(srcPath, path.join(distDir, file));
  }
}

fs.cpSync(path.join(rootDir, 'src'), path.join(distDir, 'src'), { recursive: true });

const buildMeta = {
  builtAt: new Date().toISOString(),
  commit: process.env.GITHUB_SHA || 'local',
  nodeVersion: process.version
};
fs.writeFileSync(path.join(distDir, 'build-info.json'), JSON.stringify(buildMeta, null, 2));

console.log('Build completed -> dist/');
