# Demo CI/CD GitHub Actions với AWS / Azure ($0 Free Tier)

Dự án demo Node.js + Express minh họa quy trình CI/CD tự động hoàn toàn (zero-touch): push code lên GitHub -> tự động lint, test, build -> deploy lên Public Cloud với chi phí **$0**.

## Chạy cục bộ

```bash
npm install
npm run lint
npm test
npm run build
npm start
```

Mở `http://localhost:3000` hoặc `http://localhost:3000/health`.

## Các workflow GitHub Actions

1. `.github/workflows/ci.yml`: Chạy trên mỗi Pull Request vào `main` (lint, test, build, upload artifact).
2. `.github/workflows/cd-aws-lambda.yml`: Deploy lên **AWS Lambda** (Always Free: 1M requests/tháng, handler `src/lambda.handler`, xác thực qua OIDC).
   - Secrets cần tạo: `AWS_ROLE_ARN`
   - Variables cần tạo: `ENABLE_AWS_DEPLOY=true`, `AWS_REGION`, `AWS_LAMBDA_NAME`, `AWS_LAMBDA_URL` (tùy chọn để smoke test)
3. `.github/workflows/cd-azure-webapp.yml`: Deploy lên **Azure App Service F1 Free** ($0 vĩnh viễn, Node 20 LTS, xác thực qua OIDC).
   - Secrets cần tạo: `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`
   - Variables cần tạo: `ENABLE_AZURE_DEPLOY=true`, `AZURE_WEBAPP_NAME`
