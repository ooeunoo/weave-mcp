#!/usr/bin/env python3
"""
Notion MCP Server

Notion workspace and page management
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

import logging
from mcp.server.fastmcp import FastMCP

# Import registration functions
from notion.tools import register_tools
from notion.resources import register_resources

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """Main entry point for Notion MCP Server."""
    logger.info("Starting Notion MCP Server...")

    # Create the MCP server
    mcp = FastMCP("Notion")

    # Register tools and resources
    register_tools(mcp)
    register_resources(mcp)

    # Run the server with stdio transport
    mcp.run(transport="stdio")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Server error: {e}")
        raise
