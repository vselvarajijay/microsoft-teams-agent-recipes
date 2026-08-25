# AWS setup

Shared prerequisites for recipes whose backend runs on AWS. Recipe READMEs link here
instead of repeating it.

## Accounts & access

- An AWS account with permission to create the services a recipe uses (Bedrock, Lambda,
  Amazon Connect, Lex, DynamoDB, Secrets Manager, IAM).
- **Bedrock model access** enabled for the models the recipe uses (request access in the
  Bedrock console per region).

## CLIs / tools

- [AWS CLI v2](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
  configured (`aws configure` or SSO).
- [Terraform](https://developer.hashicorp.com/terraform/install) ≥ 1.6.
- Python 3.11+.

## Credentials for Terraform / CI

- Local: `aws configure` profile, exported via `AWS_PROFILE`.
- CI: prefer **GitHub OIDC → IAM role** (no long-lived keys). See `.github/workflows/deploy.yml`.

## Remote state (recommended)

- S3 bucket for Terraform state + DynamoDB table for state locking. Referenced from each
  recipe's `infra/backend.tf`.

## Secrets

- Store API keys / bot credentials in **AWS Secrets Manager**; Terraform references them by
  ARN, the app reads them at runtime. Never commit secrets.
