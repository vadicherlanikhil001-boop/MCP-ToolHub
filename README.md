# MCP Integration Platform

A Python-based platform for connecting to existing Model Context Protocol (MCP) servers, building MCP server integrations, discovering tools, and connecting external APIs with AI applications.

## Objectives

- Connect to existing MCP servers.
- Build and expose custom MCP tools using FastMCP.
- Discover available tools, resources, and prompts.
- Invoke remote MCP tools.
- Read MCP resources.
- Retrieve MCP prompts.
- Support multiple MCP transports.
- Integrate external APIs as MCP tools.
- Integrate LLM capabilities with MCP tools.
- Provide a reusable foundation for multi-server and AI-powered integrations.

## Architecture

The platform supports both MCP client and server capabilities.

**MCP Client**
- Connects to existing MCP servers.
- Discovers available tools, resources, and prompts.
- Invokes tools and retrieves resources and prompts.
- Supports multiple transport mechanisms.

**MCP Server**
- Exposes custom tools through FastMCP.
- Integrates external services and APIs.
- Makes external API functionality accessible through the MCP protocol.

### Current WeatherAPI Integration

The platform currently integrates WeatherAPI as an MCP tool.

The `get_current_weather` tool retrieves current weather conditions for a specified city.

**Weather information returned:**
- Location, region, and country
- Temperature in Celsius
- Feels-like temperature
- Weather condition
- Humidity
- Wind speed
- Last updated timestamp

**Integration workflow:**

```text
MCP Client
    |
    v
MCP Server (FastMCP)
    |
    v
Weather MCP Tool
    |
    v
WeatherAPI
    |
    v
Weather Data Response
```

The integration has been verified through an end-to-end STDIO MCP client test, including tool discovery and successful tool execution.

## Supported Transports

- Streamable HTTP
- Server-Sent Events (SSE)
- STDIO

## Technology Stack

- Python 3.11+
- MCP Python SDK
- FastMCP
- Pydantic
- Pydantic Settings
- OpenAI API
- HTTPX
- WeatherAPI
- pytest
- python-dotenv

## Project Structure

```text
MCP_Integration_Platform/
├── docs/
├── examples/
├── src/
│   └── mcp_platform/
│       ├── __init__.py
│       ├── client.py
│       ├── config.py
│       ├── server.py
│       ├── llm/
│       │   ├── __init__.py
│       │   └── openai_client.py
│       ├── resources/
│       │   └── __init__.py
│       └── tools/
│           ├── __init__.py
│           ├── code_review_tools.py
│           └── weather_tools.py
├── tests/
├── .env.example
├── .gitignore
├── pyproject.toml
└── requirements.txt
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/MCP-Integration-Platform.git
cd MCP-Integration-Platform
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate it on Linux/macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
pip install -e .
```

### 4. Configure environment variables

Copy `.env.example` to `.env`.

```powershell
Copy-Item .env.example .env
```

Configure the required environment variables:

```env
# LLM configuration
OPENAI_API_KEY=

# WeatherAPI configuration
WEATHER_API_KEY=

# MCP server configuration
MCP_TRANSPORT=stdio
MCP_SERVER_COMMAND=
MCP_SERVER_ARGS=[]
MCP_SERVER_ENV={}
```

Keep API keys and credentials private. Never commit `.env` to Git.

## Running the MCP Server

Start the platform's MCP server using:

```bash
python -m mcp_platform.server
```

The server uses STDIO transport by default.

## MCP Client Usage

The platform provides an asynchronous MCP client.

Example:

```python
import asyncio

from mcp_platform.client import MCPClient


async def main():
    async with MCPClient() as client:
        tools = await client.list_tools()

        for tool in tools.tools:
            print(tool.name)

asyncio.run(main())
```

The client supports tool discovery, tool execution, resource access, and prompt retrieval.

## Weather MCP Tool

Example of invoking the WeatherAPI integration through the MCP client:

```python
import asyncio
import sys

from mcp_platform.client import MCPClient
from mcp_platform.config import Settings


async def main():
    config = Settings(
        mcp_transport="stdio",
        mcp_server_command=sys.executable,
        mcp_server_args='["-m", "mcp_platform.server"]',
    )

    async with MCPClient(config) as client:
        result = await client.call_tool(
            "get_current_weather",
            {"city": "Hyderabad"},
        )

        print(result)


asyncio.run(main())
```

## Available MCP Tools

| Tool | Description |
|---|---|
| `ping` | Checks whether the MCP server is responding. |
| `get_platform_info` | Returns platform name, version, and status. |
| `get_current_weather` | Retrieves current weather conditions for a specified city. |

## Testing

Run the automated test suite:

```bash
pytest -v
```

## Security

- Store API keys and credentials in environment variables.
- Never commit `.env` or other files containing secrets.
- Connect only to trusted MCP servers.
- Review available tools and their input schemas before invoking them.
- Validate external API responses and handle request failures.
- Use appropriate timeouts for external API calls.

## Future Enhancements

- Additional external API integrations.
- Multi-server MCP connection management.
- Expanded MCP resource and prompt implementations.
- LLM-powered tool selection and orchestration.
- Improved logging, monitoring, and error handling.
- Integration testing across multiple MCP transports.

---

**MCP Integration Platform**  
A modular foundation for MCP connectivity, external service integration, and AI-powered tool orchestration.