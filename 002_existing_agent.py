"""
NEW 02: Use Existing Azure AI Foundry Agent (Interactive Demo)

This demo connects to an EXISTING agent in Azure AI Foundry.
You'll need to update the .env02 file with your agent ID.
"""

import asyncio
import os
from dotenv import load_dotenv

from agent_framework.foundry import FoundryAgent
from azure.ai.projects.aio import AIProjectClient
from azure.identity.aio import AzureCliCredential

# Load environment variables
load_dotenv('.env01')

PROJECT_ENDPOINT = os.getenv("AZURE_AI_PROJECT_ENDPOINT")
AGENT_NAME = os.getenv("AZURE_AI_AGENT_NAME") or os.getenv("AZURE_AI_AGENT_ID")
AGENT_VERSION = os.getenv("AZURE_AI_AGENT_VERSION")


async def main():
    """Interactive demo: Connect to existing agent."""

    if not AGENT_NAME:
        raise ValueError(
            "Missing agent name. Set AZURE_AI_AGENT_NAME in .env02 (or AZURE_AI_AGENT_ID for backward compatibility)."
        )
    
    print("\n" + "="*70)
    print("🔗 DEMO: Connect to Existing Azure AI Foundry Agent")
    print("="*70)
    
    print(f"\n📋 Connecting to agent: {AGENT_NAME}")
    
    async with AzureCliCredential() as credential:
        async with AIProjectClient(
            endpoint=PROJECT_ENDPOINT,
            credential=credential,
            allow_preview=True,
        ) as project_client:
            async with FoundryAgent(
                project_client=project_client,
                allow_preview=True,
                agent_name=AGENT_NAME,
                agent_version=AGENT_VERSION,
                name=AGENT_NAME,
            ) as agent:
                print("✅ Connected successfully!")
        
                print("\n" + "="*70)
                print("💬 Interactive Chat (Type 'quit' to exit)")
                print("="*70 + "\n")

                while True:
                    # Get user input
                    user_input = input("You: ")

                    if user_input.lower() in ['quit', 'exit', 'q']:
                        print("\n👋 Goodbye!")
                        break

                    if not user_input.strip():
                        continue

                    # Get streaming response
                    print("Agent: ", end="", flush=True)
                    async for chunk in agent.run(user_input, stream=True):
                        if chunk.text:
                            print(chunk.text, end="", flush=True)
                    print("\n")


if __name__ == "__main__":
    asyncio.run(main())