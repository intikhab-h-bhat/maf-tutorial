# 001_create_agent.py

## Purpose
Create a **new persistent agent** in Azure AI Foundry, then chat with it interactively.

Use this script when you want to:
- Provision a new agent version in Foundry
- Store that agent in the cloud for reuse
- Chat immediately with the newly created version

---

## Step-by-step flow
1. Load environment variables from `.env01`.
2. Read:
   - `AZURE_AI_PROJECT_ENDPOINT`
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME`
3. Open Azure authentication context using `AzureCliCredential`.
4. Open Foundry project client (`AIProjectClient`).
5. Create a timestamp-based agent name.
6. Call `project_client.agents.create_version(...)` with `PromptAgentDefinition`.
7. Open the created agent through `FoundryAgent(...)`.
8. Start chat loop:
   - read user input
   - skip blank messages
   - stream response tokens with `agent.run(..., stream=True)`
9. Exit on `quit/exit/q`.

---

## Packages and methods used (what + when)

### `dotenv`
- `load_dotenv('.env01')`
  - **What:** Loads key-value config from file into process environment.
  - **When:** Use for local development instead of hardcoding secrets/endpoints.

### `os`
- `os.getenv(key)`
  - **What:** Reads environment variable values.
  - **When:** Use for endpoint names, deployment names, keys, toggles.

### `azure.identity.aio`
- `AzureCliCredential()`
  - **What:** Uses your logged-in Azure CLI identity (async credential).
  - **When:** Use in dev environments where `az login` is already done.

### `azure.ai.projects.aio`
- `AIProjectClient(endpoint=..., credential=..., allow_preview=True)`
  - **What:** Async client to manage Foundry project resources (agents, etc.).
  - **When:** Use when creating/updating/listing Foundry resources.

### `azure.ai.projects.models`
- `PromptAgentDefinition(model=..., instructions=...)`
  - **What:** Defines model + system instructions for a prompt-based agent version.
  - **When:** Use when creating a new agent version.

### `agent_framework.foundry`
- `FoundryAgent(...)`
  - **What:** Agent Framework wrapper to run chat against a Foundry-hosted agent.
  - **When:** Use after agent exists in Foundry.
- `agent.run(user_input, stream=True)`
  - **What:** Streams incremental response chunks.
  - **When:** Use for interactive UX and token-by-token display.

### `asyncio`
- `asyncio.run(main())`
  - **What:** Runs the async entrypoint.
  - **When:** Standard pattern for async scripts.

### `datetime`
- `datetime.utcnow().strftime(...)`
  - **What:** Produces unique time-based suffix for agent names.
  - **When:** Use to avoid name collisions.

---

## Where this script fits
Choose this script over others when your primary goal is **agent creation + persistence** in Foundry.
