# 004_file_search_tool.py

## Purpose
Use a Foundry chat agent with the **File Search tool** connected to a vector store.

Use this script when you want to:
- Ground responses on uploaded documents
- Perform retrieval-augmented Q&A in Foundry
- Enforce document-based answering (instead of pure model memory)

---

## Step-by-step flow
1. Load `.env01`.
2. Read project endpoint, model deployment, and `VECTOR_STORE_ID`.
3. Validate vector store ID:
   - must be set
   - must start with `vs`
4. Authenticate using `AzureCliCredential`.
5. Open `AIProjectClient`.
6. Create `FoundryChatClient`.
7. Build agent with `FoundryChatClient.get_file_search_tool(...)`.
8. Chat interactively and stream responses.
9. Catch `ChatClientException` and print friendly troubleshooting hints.

---

## Packages and methods used (what + when)

### `dotenv`
- `load_dotenv('.env01')`
  - Load Foundry endpoint/model/vector store config.

### `os`
- `os.getenv(...)`
  - Read environment variables for runtime config.

### `azure.identity.aio`
- `AzureCliCredential()`
  - Authenticate through Azure CLI identity.

### `azure.ai.projects.aio`
- `AIProjectClient(...)`
  - Access Foundry project context needed by chat client.

### `agent_framework.foundry`
- `FoundryChatClient(project_client=..., model=...)`
  - Foundry-backed chat client.
- `FoundryChatClient.get_file_search_tool(vector_store_ids=[...], max_num_results=...)`
  - Tool factory for retrieval over Foundry vector store.
  - Use when you need document grounding.
- `.as_agent(instructions=..., tools=[...])`
  - Creates an agent using those tools.
- `agent.run(..., stream=True)`
  - Streams chat output.

### `agent_framework.exceptions`
- `ChatClientException`
  - Catches service/client request failures and avoids hard crashes.

### `asyncio`
- `asyncio.run(main())`
  - Async script entrypoint.

---

## Where this script fits
Use for **RAG-style document Q&A** where retrieval quality depends on correct `vs_...` vector store IDs.
