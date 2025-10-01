#!/usr/bin/env python3
"""
Airbnb MCP Server

Airbnb listing search and property details MCP server
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

import logging
from mcp.server.fastmcp import FastMCP

# Import registration functions
from airbnb.tools import register_tools
from airbnb.resources import register_resources

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """Main entry point for Airbnb MCP Server."""
    logger.info("Starting Airbnb MCP Server...")

    # Create the MCP server
    mcp = FastMCP("Airbnb")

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
