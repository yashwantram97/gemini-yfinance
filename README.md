# Simple Chat System

A minimalistic chat application powered by Google Gemini 2.5 Flash with MCP (Model Context Protocol) integration, built with FastAPI backend and React frontend.

## Setup

1. **Environment Configuration**
   ```bash
   cp env.example .env
   # Edit .env and add your Google Gemini API key
   ```

2. **Run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

3. **Access the Application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000

## Features

- Clean, minimalistic chat interface
- Real-time responses from Google Gemini 2.5 Flash
- **MCP (Model Context Protocol) integration** for extended AI capabilities
- Server-sent events for streaming responses
- Responsive design for mobile and desktop
- Docker containerization for easy deployment
- Built-in MCP server with custom functions (greetings, time queries)

## Tech Stack

- **Backend**: FastAPI with uv package manager
- **Frontend**: React with Vite
- **AI**: Google Gemini 2.5 Flash with MCP integration
- **MCP Server**: Custom functions for enhanced AI capabilities
- **Real-time**: Server-Sent Events (SSE)
- **Containerization**: Docker & Docker Compose

## API Endpoints

- `GET /` - Health check
- `POST /chat/stream` - Streaming chat with SSE
- `POST /chat` - Standard chat endpoint (for clients that don't support streaming)

## Development

To run in development mode:

**Backend:**
```bash
cd backend
uv sync
uv run uvicorn main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## MCP Integration

This project includes a built-in MCP server that extends Gemini's capabilities with custom functions:

- **hello_world(name)**: Greets users by name
- **get_current_time()**: Returns current date and time

For detailed MCP documentation, see [README_MCP.md](README_MCP.md).

## Project Structure

```
├── backend/                 # FastAPI backend
│   ├── main.py             # Main API with MCP integration
│   ├── mcp-server/         # MCP server implementation
│   └── pyproject.toml      # Dependencies
├── frontend/               # React frontend
├── docker-compose.yml      # Container orchestration
├── .gitignore             # Git ignore rules
├── .dockerignore          # Docker ignore rules
└── env.example            # Environment template
```
