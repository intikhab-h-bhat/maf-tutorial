# 002_existing_agent.py

## Purpose
Connect to an **already existing** Azure AI Foundry agent and chat with it.

Use this script when you want to:
- Reuse an existing agent configuration
- Avoid creating a new version every run
- Validate/chat with a specific named agent

---

## Step-by-step flow
1. Load config from `.env01` (note: message mentions `.env02`, but code loads `.env01`).
2. Read endpoint, agent name, optional version.
3. Validate `AGENT_NAME` and raise `ValueError` if missing.
4. Authenticate with `AzureCliCredential`.
5. Create `AIProjectClient` for Foundry endpoint.
6. Create `FoundryAgent` binding to `agent_name` (+ optional `agent_version`).
7. Enter chat loop and stream replies with `agent.run(..., stream=True)`.
8. Exit on `quit/exit/q`.

---

## Packages and methods used (what + when)

### `dotenv`
- `load_dotenv('.env01')`
  - Load runtime configuration for local use.

### `os`
- `os.getenv(...)`
  - Read endpoint/name/version values.

### `azure.identity.aio`
- `AzureCliCredential()`
  - Reuse Azure CLI login for authentication.

### `azure.ai.projects.aio`
- `AIProjectClient(...)`
  - Connect to the Foundry project and agent resources.

### `agent_framework.foundry`
- `FoundryAgent(project_client=..., agent_name=..., agent_version=...)`
  - Attach to an existing Foundry agent.
- `agent.run(prompt, stream=True)`
  - Stream response chunks.

### `asyncio`
- `asyncio.run(main())`
  - Async entrypoint execution.

---

## Where this script fits
Use this when the agent already exists and you just need **interactive usage/testing**.
