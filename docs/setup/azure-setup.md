# Azure setup

Shared prerequisites for recipes whose backend (or Teams channel) runs on Azure. Recipe
READMEs link here instead of repeating it.

## Accounts & access

- An Azure subscription with permission to create App Registrations, Azure Bot Service,
  and the compute/model services a recipe uses.
- **Azure Bot registration** — required for *every* Teams bot recipe (this is how Teams
  routes messages), regardless of where the backend runs.
- **Azure OpenAI** access (if the recipe uses it) — approved resource + deployed model.

## CLIs / tools

- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) (`az login`).
- [Terraform](https://developer.hashicorp.com/terraform/install) ≥ 1.6.
- Python 3.11+.
- A tunneling tool for local dev (VS Code / `devtunnel`, or ngrok) to expose the bot endpoint.

## Credentials for Terraform / CI

- Local: `az login` + set `ARM_SUBSCRIPTION_ID`.
- CI: prefer **GitHub OIDC → Azure service principal (federated credentials)**. See
  `.github/workflows/deploy.yml`.

## Remote state (recommended)

- Azure Storage account + blob container for Terraform state (azurerm backend), referenced
  from each recipe's `infra/backend.tf`.

## Secrets

- Store bot app id/password and API keys in **Azure Key Vault**; Terraform references them,
  the app reads them at runtime. Never commit secrets.
