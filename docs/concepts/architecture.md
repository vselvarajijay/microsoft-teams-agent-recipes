# Architecture: how Teams, the agent, and your cloud fit together

Every recipe follows the same request path. Only the boxes on the right change per cloud.

## Text agent (conversational bot)

```
 Microsoft Teams client
        │  user message
        ▼
 Azure Bot Service  ────────────►  Bot messaging endpoint (HTTPS)
 (channel + auth)                        │  aiohttp + Bot Framework adapter (src/app.py)
                                         ▼
                                   Agent logic (src/bot.py)
                                         │
             ┌───────────────────────────┼───────────────────────────┐
             ▼                                                         ▼
   AWS backend                                              Azure backend
   • Bedrock (LLM)                                          • Azure OpenAI (LLM)
   • Lambda / Fargate (host)                                • App Service / Container Apps
   • DynamoDB (state)                                       • Cosmos DB (state)
   • Secrets Manager                                        • Key Vault
```

Note: the Teams **channel** always registers through Azure Bot Service (that's how Teams
routes messages), even when the agent's compute + model run on AWS. That's the essence of
the hybrid recipes.

## Voice agent (calling / meetings)

```
 Teams call / meeting audio
        │
        ▼
 Media/calling bridge
   • Azure:  Azure Communication Services (ACS) Call Automation
   • AWS:    Amazon Connect + Chime SDK (SIP/telephony bridge)
        │  streamed audio
        ▼
 Speech pipeline: STT ─► agent (LLM) ─► TTS
   • Azure:  Azure Speech            • AWS: Transcribe / Bedrock / Polly
        │  synthesized audio
        ▼
   back into the call
```

## Cross-cloud principle

- **Teams is the front door** — bot registration and calling always touch Microsoft/Azure.
- **The brains are portable** — LLM, business logic, state, and infra can run on AWS, Azure,
  or split. Recipes make the boundary explicit so you can swap the backend.
