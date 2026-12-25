
"""Configuration for connecting to MCP servers and external APIs."""

from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application configuration loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    # Application information
    app_name: str = "MCP Integration Platform"
    app_version: str = "0.1.0"

    # MCP server configuration
    mcp_transport: Literal[
        "streamable_http",
        "sse",
        "stdio",
    ] = "streamable_http"

    mcp_server_url: str | None = None
    mcp_server_command: str | None = None

    mcp_server_args: str = "[]"
    mcp_server_env: str = "{}"

    # LLM configuration
    openai_api_key: str | None = Field(default=None)
    openai_model: str = "gpt-4o-mini"

    # External API configuration
    weather_api_key: str | None = Field(default=None)

    # Logging configuration
    log_level: str = "INFO"

    @field_validator("mcp_server_args")
    @classmethod
    def validate_server_args(cls, value: str) -> str:
        """Validate MCP server arguments as a JSON list."""
        parsed = json.loads(value)

        if not isinstance(parsed, list):
            raise ValueError("MCP_SERVER_ARGS must be a JSON list.")

        if not all(isinstance(item, str) for item in parsed):
            raise ValueError(
                "Every MCP server argument must be a string."
            )

        return value

    @field_validator("mcp_server_env")
    @classmethod
    def validate_server_env(cls, value: str) -> str:
        """Validate MCP server environment variables as a JSON object."""
        parsed = json.loads(value)

        if not isinstance(parsed, dict):
            raise ValueError("MCP_SERVER_ENV must be a JSON object.")

        if not all(
            isinstance(key, str) and isinstance(item, str)
            for key, item in parsed.items()
        ):
            raise ValueError(
                "STDIO environment keys and values must be strings."
            )

        return value

    def get_server_args(self) -> list[str]:
        """Return MCP server arguments as a Python list."""
        return json.loads(self.mcp_server_args)

    def get_server_env(self) -> dict[str, str]:
        """Return MCP server environment variables as a dictionary."""
        return json.loads(self.mcp_server_env)


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()


settings = get_settings()
