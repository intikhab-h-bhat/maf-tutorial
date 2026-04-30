# Microsoft Agentic Framework (Python) — Complete Guide

This repository demonstrates how to build and run AI agents using **Microsoft Agentic Framework** (also called **Microsoft Agent Framework**) with Azure AI Foundry and Azure OpenAI.

---

## What is Microsoft Agentic Framework?

Microsoft Agentic Framework is a Python/.NET framework for building AI agents and multi-agent workflows.

It provides:

- A core `Agent` abstraction for conversational/task agents
- Provider integrations (OpenAI, Azure AI Foundry, Anthropic, etc.)
- Tooling support (function tools, MCP, hosted tools)
- Workflow and orchestration capabilities
- Session/history support
- Observability hooks

In this repo, you are mainly using:

- `agent-framework`
- `agent-framework-core`
- `agent-framework-foundry`
- `azure-ai-projects`

---

## Version status (important)

At the time of this setup, the installed framework packages are:

- `agent-framework==1.2.1`
- `agent-framework-core==1.2.1`
- `agent-framework-foundry==1.2.1`

These are **stable** releases (Production/Stable), not preview/beta framework builds.

> Note: Some dependencies inside the ecosystem can still be beta/preview (for example certain Azure SDK dependencies), even when the top-level Agent Framework package is stable.

---

## Repository structure

- `001_create_agent.py`  
  Create a new Foundry agent version and chat with it interactively.

- `002_existing_agent.py`  
  Connect to an already existing Foundry agent and chat interactively.

- `003_open_ai_chat.py`  
  Direct Azure OpenAI chat example (not Foundry persisted agent).

- `requirements.txt`  
  Python dependencies for this lab.

- `.env01`, `.env02`, `.env03`  
  Environment variables for each script.

---

## Environment setup

## 1) Create and use virtual environment

### PowerShell (Windows)

Use this command to activate:

`\.venv\Scripts\Activate.ps1`

If script execution is blocked:

`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

### Alternative (works without activation)

Run scripts using the Python executable directly:

`d:/Agent_project/Microsoft_Agent-Framework/Agent-series-1/.venv/Scripts/python.exe <script_name>.py`

---

## 2) Install dependencies

`pip install -r requirements.txt`

---

## 3) Configure environment variables

### `.env01` (for creating new Foundry agent)

Required:

- `AZURE_AI_PROJECT_ENDPOINT`
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`

### `.env02` (for existing Foundry agent)

Required:

- `AZURE_AI_PROJECT_ENDPOINT`
- `AZURE_AI_AGENT_NAME` (recommended)

Optional:

- `AZURE_AI_AGENT_VERSION`
- `AZURE_AI_AGENT_ID` (legacy fallback)

### `.env03` (for direct Azure OpenAI chat)

Required:

- `AZURE_OPENAI_ENDPOINT`
- `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
- `AZURE_OPENAI_API_KEY`

Optional:

- `AZURE_OPENAI_API_VERSION`

---

## Authentication

These samples use:

- `AzureCliCredential`

So make sure you are logged in:

`az login`

If you have multiple subscriptions:

`az account set --subscription <SUBSCRIPTION_ID_OR_NAME>`

---

## Running the samples

## 1) Create a new Foundry agent

`python 001_create_agent.py`

What it does:

1. Creates a prompt agent version in Foundry
2. Connects via `FoundryAgent`
3. Starts interactive chat

## 2) Connect to an existing Foundry agent

`python 002_existing_agent.py`

What it does:

1. Uses existing `AZURE_AI_AGENT_NAME`
2. Connects via `FoundryAgent`
3. Starts interactive chat

## 3) Direct Azure OpenAI chat

`python 003_open_ai_chat.py`

What it does:

1. Uses Azure OpenAI deployment directly
2. Creates non-persistent local agent behavior
3. Starts interactive chat

---

## API migration notes (important)

Older tutorials/examples may use symbols removed in newer versions, such as:

- `from agent_framework import ChatAgent`
- `from agent_framework.azure import AzureAIAgentClient`

In current versions, use:

- `from agent_framework.foundry import FoundryAgent`
- `from azure.ai.projects.aio import AIProjectClient`

For streaming replies, use:

- `agent.run(user_input, stream=True)`

instead of old `run_stream(...)` patterns from deprecated wrappers.

---

## Common issues and fixes

## 1) `ImportError: cannot import name 'ChatAgent'`

Cause: old API usage.

Fix: migrate to `FoundryAgent` + `AIProjectClient` imports and usage.

## 2) `Missing required parameter: 'model'` during chat

Cause: connecting through wrong endpoint mode for Foundry agent requests.

Fix: initialize Foundry client/agent with preview path where required:

- `allow_preview=True`

## 3) `Cannot connect to host ...services.ai.azure.com:443`

Cause: network/proxy/firewall/DNS/VPN reachability issue.

Fix checklist:

- Verify internet access and endpoint reachability
- Check VPN/corporate firewall rules
- Confirm `AZURE_AI_PROJECT_ENDPOINT` is valid
- Retry (transient network failures can happen)

## 4) Missing `.env02` / missing agent name

Cause: env file missing or empty.

Fix: create `.env02` and set `AZURE_AI_AGENT_NAME`.

---

## Recommended best practices

- Pin dependency versions in `requirements.txt` for reproducibility
- Keep secrets only in `.env*` and never commit real keys
- Prefer explicit environment names (`AZURE_AI_AGENT_NAME`) over legacy IDs
- Add retries around network-bound calls for resilience
- Log `agent_name` and `agent_version` when creating agents for easier traceability

---

## Minimal conceptual architecture

User input → Agent Framework `FoundryAgent` → Foundry Project endpoint → Model deployment response → Streamed output to terminal.

---

## Learning resources

- Agent Framework GitHub releases (Python tags)
- Azure AI Foundry documentation
- Azure AI Projects SDK (`azure-ai-projects`) docs

---

## License

This sample repository is for learning/demo purposes. Check package licenses for production use.
