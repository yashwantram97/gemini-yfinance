# MCP Integration with Gemini

This project demonstrates how to integrate a simple MCP (Model Context Protocol) server with Google's Gemini AI using the new Google GenAI SDK.

## Project Structure

```
├── backend/                 # FastAPI backend with Gemini integration
│   ├── main.py             # Main API with MCP integration
│   ├── pyproject.toml      # Backend dependencies
│   └── mcp-server/         # Simple MCP server (nested inside backend)
│       ├── server.py       # Hello World MCP server
│       ├── pyproject.toml  # MCP server dependencies
│       └── uv.lock         # Dependency lock file
├── frontend/               # React frontend
│   ├── src/               # React source files
│   ├── package.json       # Frontend dependencies
│   └── Dockerfile         # Frontend container
├── test_mcp_integration.py # Test script for MCP integration
├── docker-compose.yml     # Container orchestration
├── env.example            # Environment variables template
├── .gitignore             # Git ignore rules
├── .dockerignore          # Docker ignore rules
└── README_MCP.md          # This file
```

## Features

### MCP Server (`backend/mcp-server/server.py`)
- **hello_world(name: str)**: Greets a user by name (default: "World")
- **get_current_time()**: Returns the current date and time

### Backend API (`backend/main.py`)
- REST API endpoint: `POST /chat`
- Integrated with Gemini 2.5 Flash
- Automatic MCP tool calling
- CORS enabled

## Setup

1. **Install dependencies for both services:**
   ```bash
   # Backend (includes MCP server dependencies)
   cd backend && uv sync

   # MCP Server (nested inside backend)
   cd mcp-server && uv sync
   ```

2. **Set up environment variables:**
   Copy the example environment file and configure:
   ```bash
   cp env.example .env
   # Edit .env and add your Google Gemini API key
   ```

3. **Run the application:**
   ```bash
   # Using Docker Compose (recommended)
   docker-compose up --build
   
   # Or run backend manually:
   cd backend
   uv run uvicorn main:app --reload
   ```

## Testing

### Test the MCP integration:
```bash
python test_mcp_integration.py
```

### Test with curl:
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, can you greet me as Alice?"}'
```

### Test with the MCP server directly:
```bash
cd backend/mcp-server
uv run python server.py
```

## Example Usage

The MCP integration allows Gemini to automatically call functions from your MCP server based on user prompts:

- **"Hello, can you greet me as Alice?"** → Calls `hello_world("Alice")`
- **"What time is it?"** → Calls `get_current_time()`
- **"Say hello to the world"** → Calls `hello_world("World")`

## Key Implementation Details

1. **New Google GenAI SDK**: Uses `from google import genai` instead of the old `google.generativeai`
2. **Built-in MCP Support**: Gemini automatically handles function calling with MCP tools
3. **Async Integration**: Uses `asyncio` and `aio` methods for proper async handling
4. **Stdio Transport**: MCP server communicates via standard input/output
5. **Session Management**: Proper MCP session initialization and cleanup

## References

- [Google Gemini API Documentation](https://ai.google.dev/gemini-api/docs/function-calling?example=meeting#mcp)
- [Model Context Protocol](https://modelcontextprotocol.io/)
