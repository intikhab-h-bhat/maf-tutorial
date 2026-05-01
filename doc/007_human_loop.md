# 007_human_loop.py

## Purpose
Demonstrate Human-in-the-Loop approval for sensitive actions.

This script provides:
- `create_file` (safe, no approval)
- `delete_file_impl` wrapped with approval requirement

Use this when you want to:
- Require user approval before dangerous tool execution
- Add governance/safety checkpoints in tool-calling agents

---

## Step-by-step flow
1. Load `.env03` and initialize `demo_files` directory.
2. Define `ApprovalRequiredTool` wrapper class.
3. Define tools:
   - `create_file(...)`
   - `delete_file_impl(...)`
4. Define `ask_user_approval(...)` callback.
5. Wrap delete function with approval wrapper and callback.
6. Build `OpenAIChatClient` and register both tools.
7. Start chat loop and stream agent responses.
8. During delete calls, wrapper asks user yes/no before executing.

---

## Packages and methods used (what + when)

### `pathlib`
- `Path(__file__).parent / "demo_files"`
  - Path-safe directory construction.
- `DEMO_DIR.mkdir(exist_ok=True)`
  - Ensures working directory exists.
- `Path.write_text(...)`, `Path.unlink()`, `Path.exists()`
  - File create/delete/check operations.

### `typing`
- `Annotated[...]`, `Callable`
  - Type metadata for tool arguments and callback signatures.

### `pydantic`
- `Field(description=...)`
  - Tool argument descriptions for schema quality.

### `agent_framework.openai`
- `OpenAIChatClient(...)`
  - Direct chat client.
- `.as_agent(..., tools=[...])`
  - Registers tools including wrapped tool object.
- `agent.run(..., stream=True)`
  - Streams responses.

### `dotenv`, `os`, `asyncio`
- Environment loading, env value retrieval, async program entry.

### standard lib (`json`, `inspect`, `traceback` inside wrapper)
- `json.loads(...)`
  - Parses nested kwargs payload when tool args arrive serialized.
- `inspect.signature(...)`
  - Maps incoming generic args to real parameter names.
- `traceback.format_exc()`
  - Produces detailed debug stack text on errors.

---

## Method purposes inside custom classes/functions

### `ApprovalRequiredTool.__init__(func, description)`
Stores original function and metadata.

### `ApprovalRequiredTool.set_approval_callback(callback)`
Injects a user-approval function so wrapper can ask before running dangerous action.

### `ApprovalRequiredTool.__call__(*args, **kwargs)`
Core execution path:
1. normalizes incoming argument structure,
2. builds approval payload,
3. requests approval,
4. executes or rejects tool call.

### `ask_user_approval(approval_info)`
Interactive yes/no gate.

### `create_file(...)`
Safe file creation helper.

### `delete_file_impl(...)`
Actual delete operation (wrapped for approval).

---

## Where this script fits
Use this as the base pattern for **approval workflows**, especially for delete/update/payment/irreversible operations.
