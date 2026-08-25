# Microsoft Teams Agent Recipes

Practical, self-contained examples for connecting **AI agents** to **Microsoft Teams** —
both **text** agents (conversational bots) and **voice** agents (calling / meetings) — and
for wiring them to whatever cloud your infrastructure already lives on.

The focus is deliberately cross-cloud: Teams is the front door, but the agent's brains and
infrastructure might run on **Azure** (Azure Bot Service, Azure OpenAI, Azure Communication
Services) or on **AWS** (Bedrock, Lex, Amazon Connect, Transcribe/Polly, Lambda) — or span
both in a hybrid setup.

> Recipes are written in **Python**. Each recipe is standalone: copy its folder, follow its
> README, and run it on its own.

---

## The mental model

Every recipe is a point in a 3-axis space:

| Axis | Options |
|------|---------|
| **Modality** | text · voice |
| **Teams surface** | conversational bot · message extension · tab · voice (calling / meetings) |
| **Backend / cloud** | Azure-native · AWS · hybrid (Teams → AWS backend) |

Recipes are organized **modality-first** — start with `recipes/text/` or `recipes/voice/`,
then pick the recipe whose cloud + use case matches yours.

---

## Recipe index

> Populated as recipes land. Keep this table the single source of truth for discovery.

### Text agents — `recipes/text/`

| Recipe | Teams surface | Cloud | Key services | Difficulty |
|--------|---------------|-------|--------------|------------|
| _(coming soon)_ | bot | AWS | Bedrock, Lambda | — |
| _(coming soon)_ | bot | Azure | Azure OpenAI | — |

### Voice agents — `recipes/voice/`

| Recipe | Teams surface | Cloud | Key services | Difficulty |
|--------|---------------|-------|--------------|------------|
| _(coming soon)_ | calling | AWS | Connect, Lex, Transcribe/Polly | — |
| _(coming soon)_ | meeting | Azure | ACS Call Automation | — |

---

## Getting started

1. Read [`docs/concepts/architecture.md`](docs/concepts/architecture.md) for how Teams,
   the agent, and your cloud fit together.
2. Set up credentials for your cloud: [`docs/setup/azure-setup.md`](docs/setup/azure-setup.md)
   or [`docs/setup/aws-setup.md`](docs/setup/aws-setup.md).
3. Pick a recipe under `recipes/`, follow its README.

## Deployment (multi-cloud, Terraform + CI/CD)

Deployments are **Terraform-first** so the same recipe can target Azure or AWS:

- Reusable modules live in [`infra/terraform/modules/`](infra/terraform/) (`aws/`, `azure/`,
  and shared building blocks). Each recipe's own `infra/` is a thin Terraform root that
  composes these modules for its chosen cloud.
- CI/CD runs through GitHub Actions in [`.github/workflows/`](.github/workflows/):
  `ci.yml` lints/validates on every PR; `deploy.yml` runs `terraform plan` on PRs and
  gated `terraform apply` on merge.

## Adding a recipe

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the recipe contract, and start from
[`templates/python-recipe/`](templates/python-recipe/).

## License

_TBD — pick a license (MIT is a common choice for a samples/recipes repo)._
