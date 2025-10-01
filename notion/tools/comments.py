"""
Notion Comments Tools
"""

from mcp.server.fastmcp import Context
from typing import Optional
import json
from notion.handlers.notion_handler import NotionHandler

notion_handler = NotionHandler()


async def get_comments(
    block_id: Optional[str] = None,
    start_cursor: Optional[str] = None,
    page_size: int = 100,
    ctx: Context = None
) -> str:
    """
    Retrieve comments

    Args:
        block_id: Optional block ID to filter comments
        start_cursor: Cursor for pagination
        page_size: Number of results per page (default: 100)
        ctx: MCP context

    Returns:
        JSON string with comments
    """
    if ctx:
        await ctx.info(f"Retrieving comments{f' for block: {block_id}' if block_id else ''}")

    try:
        result = await notion_handler.get_comments(
            block_id=block_id,
            start_cursor=start_cursor,
            page_size=page_size
        )

        if ctx:
            comment_count = len(result.get("results", []))
            await ctx.info(f"Retrieved {comment_count} comments")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to retrieve comments: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def create_comment(
    parent: str,
    rich_text: str,
    ctx: Context = None
) -> str:
    """
    Create a comment

    Args:
        parent: JSON string of parent (e.g. {"page_id": "xxx"} or {"discussion_id": "xxx"})
        rich_text: JSON string array of rich text content
        ctx: MCP context

    Returns:
        JSON string with created comment
    """
    if ctx:
        await ctx.info("Creating comment")

    try:
        parent_obj = json.loads(parent)
        rich_text_obj = json.loads(rich_text)

        result = await notion_handler.create_comment(
            parent=parent_obj,
            rich_text=rich_text_obj
        )

        if ctx:
            await ctx.info(f"Comment created: {result.get('id')}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to create comment: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)
