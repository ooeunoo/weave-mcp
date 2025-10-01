"""
Notion MCP Tools
"""

from mcp.server.fastmcp import FastMCP

# Users
from notion.tools.users import get_user, list_users, get_self

# Databases
from notion.tools.databases import create_database, get_database, update_database, query_database

# Pages
from notion.tools.pages import create_page, get_page, update_page, get_page_property

# Blocks
from notion.tools.blocks import get_block, update_block, delete_block, get_block_children, append_block_children

# Comments
from notion.tools.comments import get_comments, create_comment

# Search
from notion.tools.search import search

# File Uploads
from notion.tools.file_uploads import create_file_upload, complete_file_upload, get_file_upload, list_file_uploads


def register_tools(mcp: FastMCP):
    """
    Register all tools with the FastMCP server

    Args:
        mcp: FastMCP server instance
    """
    # Users
    mcp.tool()(get_user)
    mcp.tool()(list_users)
    mcp.tool()(get_self)

    # Databases
    mcp.tool()(create_database)
    mcp.tool()(get_database)
    mcp.tool()(update_database)
    mcp.tool()(query_database)

    # Pages
    mcp.tool()(create_page)
    mcp.tool()(get_page)
    mcp.tool()(update_page)
    mcp.tool()(get_page_property)

    # Blocks
    mcp.tool()(get_block)
    mcp.tool()(update_block)
    mcp.tool()(delete_block)
    mcp.tool()(get_block_children)
    mcp.tool()(append_block_children)

    # Comments
    mcp.tool()(get_comments)
    mcp.tool()(create_comment)

    # Search
    mcp.tool()(search)

    # File Uploads
    mcp.tool()(create_file_upload)
    mcp.tool()(complete_file_upload)
    mcp.tool()(get_file_upload)
    mcp.tool()(list_file_uploads)
