"""
Notion Users Tools
"""

from mcp.server.fastmcp import Context
from typing import Optional
import json
from notion.handlers.notion_handler import NotionHandler

# Initialize handler (will use NOTION_TOKEN environment variable)
notion_handler = NotionHandler()


async def get_user(user_id: str, ctx: Context = None) -> str:
    """
    Retrieve a user by ID

    Args:
        user_id: The ID of the user to retrieve
        ctx: MCP context

    Returns:
        JSON string with user details
    """
    if ctx:
        await ctx.info(f"Retrieving user: {user_id}")

    try:
        result = await notion_handler.get_user(user_id)

        if ctx:
            await ctx.info(f"User retrieved successfully: {user_id}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to retrieve user: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def list_users(
    start_cursor: Optional[str] = None,
    page_size: int = 100,
    ctx: Context = None
) -> str:
    """
    List all users

    Args:
        start_cursor: Cursor for pagination
        page_size: Number of results per page (default: 100)
        ctx: MCP context

    Returns:
        JSON string with list of users
    """
    if ctx:
        await ctx.info("Listing all users")

    try:
        result = await notion_handler.list_users(start_cursor=start_cursor, page_size=page_size)

        if ctx:
            user_count = len(result.get("results", []))
            await ctx.info(f"Listed {user_count} users")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to list users: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def get_self(ctx: Context = None) -> str:
    """
    Retrieve the bot user

    Args:
        ctx: MCP context

    Returns:
        JSON string with bot user details
    """
    if ctx:
        await ctx.info("Retrieving bot user")

    try:
        result = await notion_handler.get_self()

        if ctx:
            await ctx.info("Bot user retrieved successfully")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to retrieve bot user: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)
