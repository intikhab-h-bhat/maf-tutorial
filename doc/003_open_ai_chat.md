# 003_open_ai_chat.py

## Purpose
Chat directly with an Azure OpenAI deployment using Agent Framework’s OpenAI client.

Use this script when you want to:
- Skip Foundry agent persistence
- Run quick, temporary chatbot sessions
- Test endpoint/model configuration quickly

---

## Step-by-step flow
1. Load `.env03`.
2. Read endpoint, deployment name, API key, API version.
3. Build `OpenAIChatClient(...)`.
4. Convert client to temporary agent with `.as_agent(...)`.
5. Enter interactive chat loop.
6. Stream answer tokens using `agent.run(..., stream=True)`.
7. Exit on `quit/exit/q`.

---

## Packages and methods used (what + when)

### `dotenv`
- `load_dotenv('.env03')`
  - Load Azure OpenAI connection values.

### `os`
- `os.getenv(...)`
  - Read endpoint/deployment/key/version from environment.

### `agent_framework.openai`
- `OpenAIChatClient(model=..., azure_endpoint=..., api_key=..., api_version=...)`
  - Client for Azure OpenAI Responses API through Agent Framework.
  - Use when you need direct model chat without Foundry-managed agents.
- `.as_agent(instructions=..., name=...)`
  - Wraps the chat client as an agent object for tool-ready/agent-style usage.
- `agent.run(input, stream=True)`
  - Stream chat outputs progressively.

### `asyncio`
- `asyncio.run(main())`
  - Run async app entrypoint.

---

## Where this script fits
Best for **quick experiments** and direct AOAI calls; not for persistent Foundry agent lifecycle.
