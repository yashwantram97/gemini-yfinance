import os
import asyncio
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from google.genai import types
from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import sys
from pathlib import Path

# Load environment variables
load_dotenv()

app = FastAPI(title="Chat API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure Gemini client
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable not set.")
client = genai.Client(api_key=api_key)

# Configure MCP server parameters
mcp_server_path = Path(__file__).parent / "mcp-server" / "server.py"
server_params = StdioServerParameters(
    command=sys.executable,
    args=[str(mcp_server_path)],
    env=None,
)

class ChatMessage(BaseModel):
    message: str

@app.get("/")
def root():
    return {"message": "Chat API is running"}


@app.post("/chat")
async def chat(chat_message: ChatMessage):
    """Chat endpoint using REST API with MCP integration"""
    try:
        if not chat_message.message.strip():
            raise HTTPException(status_code=400, detail="Message cannot be empty")

        # Connect to MCP server and use tools with Gemini
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                # Initialize the MCP connection
                await session.initialize()

                # Generate content with MCP tools
                response = await client.aio.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=chat_message.message,
                    config=types.GenerateContentConfig(
                        temperature=0,
                        tools=[session],  # Use MCP session as tools
                    ),
                )

        if not response.text:
            raise HTTPException(status_code=500, detail="No response from Gemini")

        return {"response": response.text}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating response: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("BACKEND_PORT", 8000)))