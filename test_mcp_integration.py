#!/usr/bin/env python3
"""
Test script to demonstrate MCP integration with Gemini
"""
import asyncio
import os
from google import genai
from google.genai import types
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

async def test_mcp_with_gemini():
    """Test MCP integration with Gemini"""

    # Configure Gemini client
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set.")

    client = genai.Client(api_key=api_key)

    # Configure MCP server parameters
    mcp_server_path = Path(__file__).parent / "mcp-serve" / "server.py"
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(mcp_server_path)],
        env=None,
    )

    print("🚀 Testing MCP integration with Gemini...")
    print("=" * 50)

    # Test prompts that should trigger MCP functions
    test_prompts = [
        "Hello, can you greet me as 'Alice'?",
        "What time is it right now?",
        "Say hello to the world",
    ]

    for i, prompt in enumerate(test_prompts, 1):
        print(f"\n📝 Test {i}: {prompt}")
        print("-" * 30)

        try:
            # Connect to MCP server and use tools with Gemini
            async with stdio_client(server_params) as (read, write):
                async with ClientSession(read, write) as session:
                    # Initialize the MCP connection
                    await session.initialize()

                    # Generate content with MCP tools
                    response = await client.aio.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            temperature=0,
                            tools=[session],  # Use MCP session as tools
                        ),
                    )

            print(f"🤖 Gemini Response: {response.text}")

        except Exception as e:
            print(f"❌ Error: {str(e)}")

    print("\n" + "=" * 50)
    print("✅ MCP integration test completed!")

if __name__ == "__main__":
    asyncio.run(test_mcp_with_gemini())
