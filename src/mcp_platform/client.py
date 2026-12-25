
"""Client for connecting to existing MCP servers."""

from __future__ import annotations

import logging
from contextlib import AsyncExitStack
from typing import Any

from mcp import ClientSession, StdioServerParameters
from mcp.client.sse import sse_client
from mcp.client.stdio import stdio_client
from mcp.client.streamable_http import streamablehttp_client

from mcp_platform.config import Settings, get_settings

logger = logging.getLogger(__name__)


class MCPClient:
    """Connect to and interact with an existing MCP server."""

    def __init__(self, config: Settings | None = None) -> None:
        self.config = config or get_settings()
        self.exit_stack = AsyncExitStack()
        self.session: ClientSession | None = None

    async def connect(self) -> None:
        """Connect to the configured MCP server."""

        if self.session is not None:
            raise RuntimeError("Client is already connected.")

        transport = self.config.mcp_transport

        if transport == "streamable_http":
            if not self.config.mcp_server_url:
                raise ValueError(
                    "MCP_SERVER_URL is required for Streamable HTTP."
                )

            read_stream, write_stream, _ = (
                await self.exit_stack.enter_async_context(
                    streamablehttp_client(self.config.mcp_server_url)
                )
            )

        elif transport == "sse":
            if not self.config.mcp_server_url:
                raise ValueError("MCP_SERVER_URL is required for SSE.")

            read_stream, write_stream = (
                await self.exit_stack.enter_async_context(
                    sse_client(self.config.mcp_server_url)
                )
            )

        elif transport == "stdio":
            if not self.config.mcp_server_command:
                raise ValueError(
                    "MCP_SERVER_COMMAND is required for STDIO."
                )

            server_params = StdioServerParameters(
                command=self.config.mcp_server_command,
                args=self.config.get_server_args(),
                env=self.config.get_server_env() or None,
            )

            read_stream, write_stream = (
                await self.exit_stack.enter_async_context(
                    stdio_client(server_params)
                )
            )

        else:
            raise ValueError(f"Unsupported transport: {transport}")

        self.session = await self.exit_stack.enter_async_context(
            ClientSession(read_stream, write_stream)
        )

        await self.session.initialize()

        logger.info(
            "Connected to MCP server using %s transport.",
            transport,
        )

    def _get_session(self) -> ClientSession:
        if self.session is None:
            raise RuntimeError("Connect to an MCP server first.")
        return self.session

    async def list_tools(self) -> Any:
        """Discover tools exposed by the connected MCP server."""
        return await self._get_session().list_tools()

    async def list_resources(self) -> Any:
        """Discover resources exposed by the connected MCP server."""
        return await self._get_session().list_resources()

    async def list_prompts(self) -> Any:
        """Discover prompts exposed by the connected MCP server."""
        return await self._get_session().list_prompts()

    async def call_tool(
        self,
        tool_name: str,
        arguments: dict[str, Any] | None = None,
    ) -> Any:
        """Invoke a tool on the connected MCP server."""
        return await self._get_session().call_tool(
            tool_name,
            arguments=arguments or {},
        )

    async def read_resource(self, uri: str) -> Any:
        """Read an MCP resource by URI."""
        return await self._get_session().read_resource(uri)

    async def get_prompt(
        self,
        prompt_name: str,
        arguments: dict[str, str] | None = None,
    ) -> Any:
        """Retrieve a prompt from the connected MCP server."""
        return await self._get_session().get_prompt(
            prompt_name,
            arguments=arguments or {},
        )

    async def close(self) -> None:
        """Close the session and transport."""
        self.session = None
        await self.exit_stack.aclose()

    async def __aenter__(self) -> "MCPClient":
        await self.connect()
        return self

    async def __aexit__(
        self,
        exc_type: Any,
        exc_value: Any,
        traceback: Any,
    ) -> None:
        await self.close()
