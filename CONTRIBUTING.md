# Contributing a recipe

Every recipe follows the same **contract** so readers can move between recipes without
relearning the layout. Start by copying [`templates/python-recipe/`](templates/python-recipe/).

## Where it goes

Recipes are organized **modality-first**:

```
recipes/text/<cloud>-<usecase>/     # e.g. recipes/text/bedrock-support-bot/
recipes/voice/<cloud>-<usecase>/    # e.g. recipes/voice/connect-lex-agent/
```

Naming: `<cloud>-<usecase>` in lowercase-kebab-case. `cloud` is `azure`, `aws`, or `hybrid`.

## The recipe contract

Each recipe folder MUST contain:

```
<recipe>/
├── README.md          # required sections below
├── manifest/          # Teams app package: manifest.json + color.png + outline.png
├── src/               # Python source
│   ├── app.py         # server entrypoint (aiohttp + Bot Framework adapter)
│   ├── bot.py         # the agent / ActivityHandler logic
│   └── config.py      # env-driven configuration
├── infra/             # Terraform root that composes shared modules (see below)
├── requirements.txt   # pinned Python deps
├── .env.example       # every env var the recipe reads, with placeholder values
└── Makefile           # standard targets: setup · run · deploy · teardown
```

## Required README sections

1. **What it does** — one paragraph + the Teams surface + cloud used.
2. **Architecture** — a diagram (ASCII or image) of Teams → agent → cloud services.
3. **Prerequisites** — accounts, CLIs, quotas, tunneling tool (e.g. dev tunnels / ngrok).
4. **Setup** — step-by-step, referencing `docs/setup/` for shared cloud setup.
5. **Run locally** — `make setup && make run`, plus how to sideload the Teams app.
6. **Deploy** — `make deploy`, what it provisions.
7. **Teardown** — `make teardown`, so nobody leaks paid resources.
8. **Cost notes** — anything that bills (LLM tokens, Connect minutes, etc.).

## Standard Makefile targets

| Target | Does |
|--------|------|
| `setup` | create venv, install `requirements.txt` |
| `run` | run the bot locally against a tunnel |
| `deploy` | provision `infra/` + deploy the app |
| `teardown` | destroy everything `deploy` created |

## Infrastructure: Terraform, multi-cloud

A recipe's `infra/` is a **Terraform root module** that stays thin — it wires inputs and
composes reusable modules from the top-level [`infra/terraform/modules/`](infra/terraform/):

```
recipes/text/<recipe>/infra/
├── main.tf         # calls modules/<cloud>/... with recipe-specific inputs
├── variables.tf    # cloud target, region, names, secrets refs
├── outputs.tf      # endpoint URL, resource ids the app/CI needs
├── providers.tf    # azurerm or aws provider config
└── backend.tf      # remote state (per-recipe key)
```

Rules:
- **No hardcoded secrets.** Read from the cloud's secret store (AWS Secrets Manager / Azure
  Key Vault) or CI-injected variables.
- **One cloud per root, shared modules underneath.** If a recipe supports both clouds, use a
  `cloud` variable + module selection, or ship `infra/aws/` and `infra/azure/` roots.
- **Remote state + locking** configured in `backend.tf` (e.g. S3+DynamoDB, or azurerm blob).
- CI (`deploy.yml`) runs `terraform fmt -check`, `validate`, `plan` on PRs; `apply` is gated
  on merge to the default branch.

## After adding a recipe

Add a row to the correct table in the top-level [`README.md`](README.md) index.
