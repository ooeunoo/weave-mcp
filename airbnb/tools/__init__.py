"""
Airbnb MCP Tools
"""

from mcp.server.fastmcp import FastMCP
from airbnb.tools.airbnb_search import airbnb_search
from airbnb.tools.airbnb_listing_details import airbnb_listing_details


def register_tools(mcp: FastMCP):
    """
    Register all tools with the FastMCP server

    Args:
        mcp: FastMCP server instance
    """
    # Register Airbnb tools
    mcp.tool()(airbnb_search)
    mcp.tool()(airbnb_listing_details)
