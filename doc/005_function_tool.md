# 005_function_tool.py

## Purpose
Demonstrate one custom function tool (`calculate`) used by an agent.

Use this script when you want to:
- Add your own Python function as an agent tool
- Let the model decide when to call a function
- Build simple tool-calling workflows

---

## Step-by-step flow
1. Load `.env03` for Azure OpenAI settings.
2. Define `calculate(expression)` tool.
3. Build `OpenAIChatClient` and convert to agent via `.as_agent(...)`.
4. Register tool list: `[calculate]`.
5. Start interactive loop and stream responses.

---

## Packages and methods used (what + when)

### `typing`
- `Annotated[...]`
  - Adds metadata to function parameters for better tool schema clarity.

### `pydantic`
- `Field(description=...)`
  - Adds rich descriptions used by model/tool calling schema.
  - Use when defining tool parameters to improve model selection and argument quality.

### `dotenv`
- `load_dotenv('.env03')`
  - Load AOAI runtime values.

### `agent_framework.openai`
- `OpenAIChatClient(...)`
  - Direct Azure OpenAI chat client.
- `.as_agent(..., tools=[calculate])`
  - Registers tool(s) for model-triggered function calling.
- `agent.run(..., stream=True)`
  - Streams output.

### Built-in Python behavior used
- `eval(expression, safe_globals, safe_locals)`
  - Evaluates math expression in restricted namespace.
  - Use with caution; keep namespace tightly controlled (as done here).

### `asyncio`
- `asyncio.run(main())`
  - Async entrypoint.

---

## Where this script fits
Use this as a baseline for **single-tool function-calling agents**.
