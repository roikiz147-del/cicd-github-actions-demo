# Demo CI/CD GitHub Actions với GitHub Pages & Vercel ($0 Free Tier)

Dự án demo Node.js + Express minh họa quy trình CI/CD tự động hoàn toàn (zero-touch): push code lên GitHub -> tự động lint, test, build -> deploy lên Public Cloud với chi phí **$0** (không cần thẻ tín dụng).

## Chạy cục bộ

```bash
npm install
npm run lint
npm test
npm run build
npm start
```

Mở `http://localhost:3000`, `http://localhost:3000/health`, hoặc `http://localhost:3000/api/sum?a=2&b=3`.

## Các workflow GitHub Actions

1. `.github/workflows/ci.yml`: Chạy trên mỗi Pull Request vào `main` (lint, test, build, upload `dist-artifact`).
2. `.github/workflows/cd-github-pages.yml`: Tự động build static bundle (`dist/pages`) và deploy lên **GitHub Pages** khi push lên `main`.
3. `.github/workflows/cd-vercel.yml`: Tự động chạy test & deploy full Express app (`api/index.js` + `vercel.json`) lên **Vercel** và smoke-test `/health`.
   - Secret cần tạo: `VERCEL_TOKEN`
   - Variable cần tạo: `ENABLE_VERCEL_DEPLOY=true`
