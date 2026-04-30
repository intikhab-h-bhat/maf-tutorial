"""
NEW 01: Create Azure AI Foundry Agent (Interactive Demo)

This is an INTERACTIVE demo where you can create a new agent in Azure AI Foundry
and chat with it in real-time.

The agent is persistent and will be saved to Azure AI Foundry service.
"""

import asyncio
import os
from datetime import datetime
from dotenv import load_dotenv

from agent_framework.foundry import FoundryAgent
from azure.identity.aio import AzureCliCredential
from azure.ai.projects.aio import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition

# Load environment variables
load_dotenv('.env01')

PROJECT_ENDPOINT = os.getenv("AZURE_AI_PROJECT_ENDPOINT")
MODEL_DEPLOYMENT = os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME")


async def main():
    """Interactive demo: Create agent and chat."""
    
    print("\n" + "="*70)
    print("🤖 DEMO: Create Azure AI Foundry Agent (Interactive)")
    print("="*70)
    
    async with AzureCliCredential() as credential:
        # Create the agent in Azure AI Foundry
        async with AIProjectClient(
            endpoint=PROJECT_ENDPOINT,
            credential=credential,
            allow_preview=True,
        ) as project_client:
            
            print("\n📋 Creating new agent in Azure AI Foundry...")
            
            agent_name = f"demo-assistant-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"

            created_agent = await project_client.agents.create_version(
                agent_name=agent_name,
                definition=PromptAgentDefinition(
                    model=MODEL_DEPLOYMENT,
                    instructions="You are a helpful AI assistant. Be concise and friendly.",
                ),
            )
            
            print(f"✅ Agent created successfully!")
            print(f"   Agent Name: {created_agent.name}")
            print(f"   Agent Version: {created_agent.version}")
            
            # Now use the agent for chat
            async with FoundryAgent(
                project_client=project_client,
                allow_preview=True,
                agent_name=created_agent.name,
                agent_version=created_agent.version,
                name=created_agent.name,
            ) as agent:
                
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
                    
                    # Get response from agent
                    print("Agent: ", end="", flush=True)
                    async for chunk in agent.run(user_input, stream=True):
                        if chunk.text:
                            print(chunk.text, end="", flush=True)
                    print("\n")


if __name__ == "__main__":
    asyncio.run(main())