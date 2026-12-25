
"""MCP server entry point for the MCP Integration Platform."""

from __future__ import annotations

import logging

from mcp.server.fastmcp import FastMCP

from mcp_platform.config import settings
from mcp_platform.tools.weather_tools import get_current_weather


# Configure application logging.
logging.basicConfig(
    level=settings.log_level.upper(),
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger(__name__)


# Initialize the MCP server.
mcp = FastMCP(settings.app_name)


@mcp.tool()
def ping() -> str:
    """Check whether the MCP server is responding."""
    return "MCP Integration Platform is running."


@mcp.tool()
def get_platform_info() -> dict[str, str]:
    """Return basic information about the MCP platform."""
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "status": "running",
    }


# Register the weather tool.
mcp.tool()(get_current_weather)


def main() -> None:
    """Start the MCP server using STDIO transport."""
    logger.info("Starting %s...", settings.app_name)
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
