# 006_multiple_tools.py

## Purpose
Show one agent using **multiple function tools** (weather, calculator, time).

Use this script when you want to:
- Offer multiple capabilities in one assistant
- Let the model choose the right tool automatically
- Prototype tool-routing behavior

---

## Step-by-step flow
1. Load `.env03` config.
2. Define tool functions:
   - `get_weather(location)`
   - `calculate(expression)`
   - `get_time(timezone)`
3. Build `OpenAIChatClient` and convert to agent.
4. Register all tools in one list.
5. Run interactive loop with streaming outputs.

---

## Packages and methods used (what + when)

### `typing` + `pydantic`
- `Annotated[...]` + `Field(description=...)`
  - Define tool argument schema clearly.
  - Use to improve function-call argument quality.

### `requests`
- `requests.get(url, timeout=5)`
  - Calls external HTTP API (`worldtimeapi.org`) for timezone data.
  - Use for simple synchronous API calls from tools.

### `datetime`
- Imported but not used directly in current code.

### `agent_framework.openai`
- `OpenAIChatClient(...)`
  - Direct AOAI chat client.
- `.as_agent(..., tools=[...])`
  - Registers multiple tools.
- `agent.run(..., stream=True)`
  - Streams final agent response.

### `dotenv`, `os`, `asyncio`
- Standard env loading, variable reading, and async entrypoint handling.

---

## Where this script fits
Use for **multi-tool orchestration demos** and testing model tool-selection behavior.
