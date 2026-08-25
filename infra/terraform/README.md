# Terraform: reusable multi-cloud modules

Shared, opinionated building blocks so recipes don't reinvent infrastructure. A recipe's
`infra/` is a thin **root** that composes these modules for its chosen cloud.

```
infra/terraform/
├── modules/
│   ├── aws/
│   │   ├── bot-compute/      # Lambda/Fargate host + API endpoint for the bot
│   │   ├── bedrock-access/   # IAM + model access for Bedrock
│   │   └── secrets/          # Secrets Manager wiring
│   ├── azure/
│   │   ├── bot-service/      # Azure Bot registration + Teams channel
│   │   ├── app-host/         # App Service / Container Apps host
│   │   └── openai/           # Azure OpenAI resource + deployment
│   └── shared/
│       └── teams-app/        # packages the Teams manifest (zip) as an artifact
└── README.md
```

## Conventions

- **Modules are cloud-scoped** (`aws/`, `azure/`) with a small `shared/` for cloud-agnostic
  pieces (e.g. building the Teams app package).
- Each module exposes minimal `variables.tf` / `outputs.tf`; recipes pass names, regions,
  and secret references in.
- **State is per-recipe**, configured in the recipe's `infra/backend.tf` — not here.
- Pin providers and `required_version` in each module; keep them 1.6+ compatible.

> These are scaffolding stubs. Flesh each module out when the first recipe needs it, then
> keep it reusable for the next.
