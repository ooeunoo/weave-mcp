"""
Notion MCP Resources
"""

from mcp.server.fastmcp import FastMCP
from .example_resource import example_resource


def register_resources(mcp: FastMCP):
    """
    Register all resources with the FastMCP server

    Args:
        mcp: FastMCP server instance
    """
    # Register resources
    mcp.resource("config://version")(example_resource)

    # TODO: Add more resource registrations here
    # mcp.resource("data://{id}")(another_resource)
