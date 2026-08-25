# <Recipe Name>

> Copy this folder to `recipes/text/<cloud>-<usecase>/` (or `recipes/voice/...`) and fill in.
> Delete these quote blocks as you go.

## What it does

> One paragraph. State the **Teams surface** (bot / message extension / calling) and the
> **cloud** (aws / azure / hybrid).

## Architecture

> Diagram of Teams → agent → cloud services. See `docs/concepts/architecture.md` for the
> canonical shapes to adapt.

## Prerequisites

> Accounts, model access, CLIs. Link to `docs/setup/aws-setup.md` or `docs/setup/azure-setup.md`.

## Setup

1. `cp .env.example .env` and fill in values.
2. `make setup`

## Run locally

```bash
make run          # starts the bot on localhost
# expose it with a tunnel (devtunnel/ngrok) and point the bot endpoint at the tunnel URL
```

Sideload the Teams app from `manifest/` (zip it, upload in Teams → Apps → Manage your apps).

## Deploy

```bash
make deploy       # terraform init/apply against your cloud
```

## Teardown

```bash
make teardown     # terraform destroy — run this to avoid leaving paid resources
```

## Cost notes

> Call out anything that bills: LLM tokens, Connect/telephony minutes, always-on compute.
