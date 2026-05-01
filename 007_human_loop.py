"""
NEW 07: Human-in-the-Loop Approval (Interactive Demo)

Simple real example with 2 functions:
1. create_file() - No approval needed (safe operation)
2. delete_file() - Requires approval (dangerous operation)

This uses a custom ApprovalRequiredTool wrapper (same pattern as file 11)
"""

import asyncio
import os
import inspect
import json
import traceback
from typing import Annotated, Callable
from pydantic import Field
from dotenv import load_dotenv
from pathlib import Path

from agent_framework.openai import OpenAIChatClient

# Load environment variables
load_dotenv('.env03')

# Configuration
ENDPOINT = os.getenv('AZURE_OPENAI_ENDPOINT')
DEPLOYMENT = os.getenv('AZURE_OPENAI_CHAT_DEPLOYMENT_NAME')
API_KEY = os.getenv('AZURE_OPENAI_API_KEY')
API_VERSION = os.getenv('AZURE_OPENAI_API_VERSION')

# Create demo directory for file operations
DEMO_DIR = Path(__file__).parent / "demo_files"
DEMO_DIR.mkdir(exist_ok=True)


# ============================================================================
# Approval System: Wrapper for functions requiring human approval
# ============================================================================

class ApprovalRequiredTool:
    """Wrapper for a function tool that requires human approval before execution."""
    
    def __init__(self, func: Callable, description: str = None):
        self.original_func = func
        self.func_name = func.__name__
        self.description = description or func.__doc__ or "No description"
        self.approval_callback = None
        # Expose wrapped function metadata/signature so tool schema generation
        # keeps the original parameters (e.g., filename) instead of empty args.
        self.__name__ = getattr(func, "__name__", "approval_required_tool")
        self.__doc__ = getattr(func, "__doc__", "")
        self.__annotations__ = getattr(func, "__annotations__", {})
        self.__signature__ = inspect.signature(func)
    
    def set_approval_callback(self, callback: Callable):
        """Set the callback function that asks user for approval."""
        self.approval_callback = callback
    
    def __call__(self, *args, **kwargs):
        """Execute the function with approval check."""
        # Debug: show what we received
        print(f"[DEBUG] Wrapper called with args={args}, kwargs={kwargs}")
        sig = self.__signature__
        actual_args = args
        actual_kwargs = dict(kwargs)

        # Handle nested argument structure from some tool-call payloads
        # e.g. kwargs={'args': 'test.txt', 'kwargs': '{}'}
        if 'args' in kwargs and 'kwargs' in kwargs:
            nested_args = kwargs.get('args', '')
            nested_kwargs_raw = kwargs.get('kwargs', '{}')

            print(f"[DEBUG] Detected nested structure - unwrapping...")
            print(f"[DEBUG] nested_args={nested_args}, nested_kwargs={nested_kwargs_raw}")

            if isinstance(nested_kwargs_raw, str):
                try:
                    nested_kwargs = json.loads(nested_kwargs_raw) if nested_kwargs_raw.strip() else {}
                except Exception:
                    nested_kwargs = {}
            elif isinstance(nested_kwargs_raw, dict):
                nested_kwargs = nested_kwargs_raw
            else:
                nested_kwargs = {}

            if isinstance(nested_args, (list, tuple)):
                nested_args_tuple = tuple(nested_args)
            elif nested_args in (None, ''):
                nested_args_tuple = ()
            else:
                nested_args_tuple = (nested_args,)

            try:
                bound = sig.bind_partial(*nested_args_tuple, **nested_kwargs)
                actual_args = bound.args
                actual_kwargs = bound.kwargs
            except Exception:
                actual_args = nested_args_tuple
                actual_kwargs = nested_kwargs

            print(f"[DEBUG] Unwrapped to args={actual_args}, kwargs={actual_kwargs}")

        # Validate required args before prompting approval
        try:
            sig.bind(*actual_args, **actual_kwargs)
        except TypeError as ex:
            required = [
                name
                for name, param in sig.parameters.items()
                if param.default is inspect._empty
                and param.kind in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY)
            ]
            missing = [name for name in required if name not in actual_kwargs]
            if len(actual_args) < len(required):
                missing = required[len(actual_args):]
            return (
                f"❌ Missing or invalid arguments for '{self.func_name}'. "
                f"Required: {required}. Received args={actual_args}, kwargs={actual_kwargs}. Details: {ex}"
            )

        approval_info = {
            "function_name": self.func_name,
            "description": self.description,
            "arguments": {
                "args": actual_args,
                "kwargs": actual_kwargs
            }
        }
        
        # Ask for approval
        if self.approval_callback:
            approved = self.approval_callback(approval_info)
        else:
            # Default: auto-approve if no callback set
            print(f"⚠️ No approval callback set, auto-approving: {self.func_name}")
            approved = True
        
        if approved:
            print(f"✅ APPROVED: Executing {self.func_name}")
            try:
                result = self.original_func(*actual_args, **actual_kwargs)
                print(f"[DEBUG] Function returned: {result}")
                return result
            except Exception as e:
                error_msg = f"❌ Error executing {self.func_name}: {e}"
                print(f"[DEBUG] {error_msg}")
                print(f"[DEBUG] Traceback: {traceback.format_exc()}")
                return error_msg
        else:
            print(f"❌ REJECTED: Not executing {self.func_name}")
            return f"⛔ Function '{self.func_name}' was rejected by the user."


# ============================================================================
# Function 1: CREATE FILE - No approval needed (safe operation)
# ============================================================================

def create_file(
    filename: Annotated[str, Field(description="Name of file to create")],
    content: Annotated[str, Field(description="Content to write in file")]
) -> str:
    """Create a new file with content. Safe operation - no approval needed."""
    try:
        file_path = DEMO_DIR / filename
        file_path.write_text(content, encoding='utf-8')
        return f"✅ File '{filename}' created successfully with {len(content)} characters"
    except Exception as e:
        return f"❌ Error creating file: {e}"


# ============================================================================
# Function 2: DELETE FILE - Implementation (requires approval via wrapper)
# ============================================================================

def delete_file_impl(
    filename: Annotated[str, Field(description="Name of file to delete")]
) -> str:
    """Delete a file. This function will be wrapped with approval requirement."""
    try:
        # Debug: show what we received
        print(f"[DEBUG] delete_file_impl called with filename='{filename}' (type: {type(filename)})")
        
        file_path = DEMO_DIR / filename
        print(f"[DEBUG] File path: {file_path}")
        print(f"[DEBUG] File exists: {file_path.exists()}")
        
        if file_path.exists():
            file_path.unlink()
            return f"🗑️ File '{filename}' deleted successfully"
        else:
            return f"⚠️ File '{filename}' not found in {DEMO_DIR}"
    except Exception as e:
        import traceback
        print(f"[DEBUG] Exception: {e}")
        print(f"[DEBUG] Traceback: {traceback.format_exc()}")
        return f"❌ Error deleting file: {e}"


# ============================================================================
# Approval Callback
# ============================================================================

def ask_user_approval(approval_info: dict) -> bool:
    """Ask the user to approve or reject a function call."""
    print("\n" + "="*70)
    print("🚨 APPROVAL REQUIRED")
    print("="*70)
    print(f"📝 Function: {approval_info['function_name']}")
    print(f"📊 Arguments:")
    
    args = approval_info['arguments']
    if args['args']:
        for i, arg in enumerate(args['args']):
            print(f"   - Arg {i+1}: {arg}")
    if args['kwargs']:
        for key, value in args['kwargs'].items():
            print(f"   - {key}: {value}")
    
    print("-" * 70)
    
    while True:
        response = input("⚠️ Do you want to APPROVE this action? (yes/no): ").strip().lower()
        if response in ['yes', 'y']:
            return True
        elif response in ['no', 'n']:
            return False
        else:
            print("   Please enter 'yes' or 'no'")


# ============================================================================
# Main Demo
# ============================================================================

async def main():
    """Run the Human-in-the-Loop demo."""
    
    print("\n" + "="*70)
    print("🔒 DEMO: Human-in-the-Loop - Create vs Delete")
    print("="*70)
    print("\n📋 This demo has 2 functions:")
    print("   ✅ create_file() - Runs immediately (no approval)")
    print("   🔒 delete_file() - Requires your approval first")
    
    # Wrap delete_file with approval requirement
    delete_file_approval = ApprovalRequiredTool(delete_file_impl, "Delete a file from the system")
    delete_file_approval.set_approval_callback(ask_user_approval)
    
    # Create agent with both functions
    # create_file runs immediately, delete_file asks for approval
    agent = OpenAIChatClient(
        model=DEPLOYMENT,
        azure_endpoint=ENDPOINT,
        api_key=API_KEY,
        api_version=API_VERSION,
    ).as_agent(
        instructions="""You are a file management assistant with access to file operations.

IMPORTANT: You MUST call the functions directly. Do NOT ask the user for permission in chat.

Rules:
1. When user asks to create a file: IMMEDIATELY call create_file() function
2. When user asks to delete a file: IMMEDIATELY call delete_file_impl() function
3. Do NOT ask for confirmation in the chat - the system will handle approvals automatically
4. Just call the function and report the result""",
        name="FileBot",
        tools=[create_file, delete_file_approval]
    )

    print(f"\n✅ Agent created with 2 functions")
    print(f"📁 Files will be created in: {DEMO_DIR.absolute()}/")

    print("\n" + "="*70)
    print("💬 Interactive Chat (Type 'quit' to exit)")
    print("="*70)
    print("\n💡 Try these commands:")
    print("   • Create a file named test.txt with some content")
    print("   • Delete test.txt")
    print("   • Create file notes.txt saying 'Hello World'")
    print("   • Delete notes.txt")

    # Chat loop
    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("\n👋 Goodbye!")
            break

        if not user_input:
            continue

        print("Agent: ", end="", flush=True)

        # Stream the response
        async for chunk in agent.run(user_input, stream=True):
            print(chunk, end="", flush=True)

        print()  # New line after response


if __name__ == "__main__":
    asyncio.run(main())