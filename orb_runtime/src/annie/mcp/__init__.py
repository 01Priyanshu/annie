"""MCP (Model Context Protocol) layer for Annie."""

from annie.mcp.client import MCPClient
from annie.mcp.protocol import MCPError, MCPNotification, MCPRequest, MCPResponse
from annie.mcp.server import MCPServer
from annie.mcp.transport import (
    InProcessTransport,
    MCPTransport,
    SSETransport,
    StdioTransport,
    StreamableHTTPTransport,
)

__all__ = [
    "MCPClient",
    "MCPError",
    "MCPNotification",
    "MCPRequest",
    "MCPResponse",
    "MCPServer",
    "MCPTransport",
    "InProcessTransport",
    "SSETransport",
    "StdioTransport",
    "StreamableHTTPTransport",
]
