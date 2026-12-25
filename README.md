
# MCP Integration Platform

A Python-based platform for connecting to existing Model Context
Protocol (MCP) servers and experimenting with their capabilities.

## Objectives

- Connect to existing MCP servers.
- Discover available tools, resources, and prompts.
- Invoke remote MCP tools.
- Read MCP resources.
- Retrieve MCP prompts.
- Support multiple MCP transports.
- Integrate LLM capabilities with MCP tools.

## Architecture

The platform operates as an MCP client.

It does not create or host its own MCP server.

## Supported Transports

- Streamable HTTP
- Server-Sent Events (SSE)
- STDIO

## Technology Stack

- Python 3.11+
- MCP Python SDK
- Pydantic
- OpenAI API
- pytest
- python-dotenv

## Project Structure

```text
MCP_Integration_Platform/
├── docs/
├── examples/
├── src/
│   └── mcp_platform/
│       ├── client.py
│       ├── config.py
│       ├── tools/
│       ├── resources/
│       └── llm/
├── tests/
├── .env.example
├── .gitignore
├── pyproject.toml
└── requirements.txt
```

## Setup

Create and activate a virtual environment.

Install dependencies:

```bash
pip install -r requirements.txt
pip install -e .
```

Copy `.env.example` to `.env` and configure the MCP server connection.

## Run the example

```bash
python examples/basic_client.py
```

## Test

```bash
pytest -v
```

## Security

Only connect to trusted MCP servers. Keep credentials in `.env`.
Review tools and their input schemas before invoking them.
