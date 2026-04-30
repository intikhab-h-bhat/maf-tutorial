"""
NEW 04: File Search Tool (Interactive Demo)

This demo shows how to use the built-in File Search Tool with Azure AI Foundry.
The agent can search through uploaded documents in a vector store.

NOTE: You need to create a vector store and upload files first in Azure AI Foundry.
"""

import asyncio
import os
from dotenv import load_dotenv

from agent_framework.exceptions import ChatClientException
from agent_framework.foundry import FoundryChatClient
from azure.ai.projects.aio import AIProjectClient
from azure.identity.aio import AzureCliCredential

# Load environment variables
load_dotenv('.env01')

PROJECT_ENDPOINT = os.getenv("AZURE_AI_PROJECT_ENDPOINT")
MODEL_DEPLOYMENT = os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME")

# IMPORTANT: Replace with your actual vector store ID from Azure AI Foundry
# You can create a vector store in the Azure AI Foundry portal and upload files
VECTOR_STORE_ID = os.getenv("VECTOR_STORE_ID", "YOUR_VECTOR_STORE_ID_HERE")


async def main():
    """Interactive demo: Agent with File Search Tool."""
    
    print("\n" + "="*70)
    print("🔍 DEMO: File Search Tool")
    print("="*70)
    
    if VECTOR_STORE_ID == "YOUR_VECTOR_STORE_ID_HERE":
        print("\n❌ Missing VECTOR_STORE_ID in .env01")
        print("   1. Go to Azure AI Foundry portal")
        print("   2. Create a Vector Store")
        print("   3. Upload documents (PDF, TXT, DOCX)")
        print("   4. Copy the Vector Store ID (starts with 'vs')")
        print("   5. Add VECTOR_STORE_ID=vs_xxx to .env01")
        return

    if not VECTOR_STORE_ID.startswith("vs"):
        print("\n❌ Invalid VECTOR_STORE_ID format")
        print(f"   Current value: {VECTOR_STORE_ID}")
        print("   Expected: an ID that starts with 'vs' (for example: vs_abc123)")
        print("   Tip: values like 'index_...' are index IDs, not vector store IDs.")
        return
    
    async with AzureCliCredential() as credential:
        async with AIProjectClient(
            endpoint=PROJECT_ENDPOINT,
            credential=credential,
            allow_preview=True,
        ) as project_client:
            chat_client = FoundryChatClient(
                project_client=project_client,
                model=MODEL_DEPLOYMENT,
            )

            agent = chat_client.as_agent(
                instructions="You are a document search assistant. Use the file search tool to find information in uploaded documents.Dont use your internal knowledge.Only use knowledge from uploaded documents",
                name="FileSearchBot",
                tools=[
                    FoundryChatClient.get_file_search_tool(
                        vector_store_ids=[VECTOR_STORE_ID],
                        max_num_results=5,
                    )
                ],
            )

            async with agent:
                print("\n✅ Agent created with File Search Tool")
                print("💡 TIP: Ask questions about documents in your vector store")

                print("\n" + "="*70)
                print("💬 Interactive Chat (Type 'quit' to exit)")
                print("="*70 + "\n")

                while True:
                    user_input = input("You: ")

                    if user_input.lower() in ['quit', 'exit', 'q']:
                        print("\n👋 Goodbye!")
                        break

                    if not user_input.strip():
                        continue

                    print("Agent: ", end="", flush=True)
                    try:
                        async for chunk in agent.run(user_input, stream=True):
                            if chunk.text:
                                print(chunk.text, end="", flush=True)
                        print("\n")
                    except ChatClientException as ex:
                        print("\n")
                        print(f"❌ Request failed: {ex}")
                        print("💡 Check network access and verify PROJECT_ENDPOINT, MODEL_DEPLOYMENT, and VECTOR_STORE_ID.")


if __name__ == "__main__":
    asyncio.run(main())