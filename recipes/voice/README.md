# Voice agent recipes

Agents that participate in Teams **calls / meetings** — streaming audio through a
speech-to-text → LLM → text-to-speech pipeline.

Voice recipes are heavier than text: they need a media/calling bridge (Azure Communication
Services on Azure, or Amazon Connect + Chime SDK on AWS) plus a speech pipeline.

Each subfolder is a standalone recipe. See [`../../CONTRIBUTING.md`](../../CONTRIBUTING.md)
for the recipe contract.

## Recipes

| Recipe | Cloud | Key services | Status |
|--------|-------|--------------|--------|
| _(coming soon)_ connect-lex-agent | AWS | Connect, Lex, Transcribe/Polly | planned |
| _(coming soon)_ acs-meeting-agent | Azure | ACS Call Automation, Azure Speech | planned |
