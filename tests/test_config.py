
"""Tests for MCP platform configuration."""

import pytest
from pydantic import ValidationError

from mcp_platform.config import Settings


def test_default_transport():
    config = Settings()
    assert config.mcp_transport == "streamable_http"


def test_supported_transports():
    for transport in ("streamable_http", "sse", "stdio"):
        config = Settings(mcp_transport=transport)
        assert config.mcp_transport == transport


def test_invalid_transport():
    with pytest.raises(ValidationError):
        Settings(mcp_transport="invalid")


def test_server_arguments():
    config = Settings(
        mcp_server_args='["--port", "8000"]'
    )
    assert config.get_server_args() == ["--port", "8000"]


def test_server_environment():
    config = Settings(
        mcp_server_env='{"MODE": "test"}'
    )
    assert config.get_server_env() == {"MODE": "test"}


def test_invalid_server_arguments():
    with pytest.raises(ValidationError):
        Settings(mcp_server_args='{"argument": "value"}')


def test_invalid_server_environment():
    with pytest.raises(ValidationError):
        Settings(mcp_server_env='["not", "an", "object"]')
