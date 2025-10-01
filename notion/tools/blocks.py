"""
Notion Blocks Tools
"""

from mcp.server.fastmcp import Context
from typing import Optional
import json
from notion.handlers.notion_handler import NotionHandler

notion_handler = NotionHandler()


async def get_block(block_id: str, ctx: Context = None) -> str:
    """
    Retrieve a block

    Args:
        block_id: The ID of the block
        ctx: MCP context

    Returns:
        JSON string with block details
    """
    if ctx:
        await ctx.info(f"Retrieving block: {block_id}")

    try:
        result = await notion_handler.get_block(block_id)

        if ctx:
            await ctx.info(f"Block retrieved: {block_id}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to retrieve block: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def update_block(
    block_id: str,
    block_data: str,
    archived: Optional[bool] = None,
    ctx: Context = None
) -> str:
    """
    Update a block

    Args:
        block_id: The ID of the block
        block_data: JSON string of block data to update
        archived: Optional boolean to archive/unarchive the block
        ctx: MCP context

    Returns:
        JSON string with updated block
    """
    if ctx:
        await ctx.info(f"Updating block: {block_id}")

    try:
        kwargs = json.loads(block_data)
        if archived is not None:
            kwargs["archived"] = archived

        result = await notion_handler.update_block(block_id, **kwargs)

        if ctx:
            await ctx.info(f"Block updated: {block_id}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to update block: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def delete_block(block_id: str, ctx: Context = None) -> str:
    """
    Delete a block

    Args:
        block_id: The ID of the block to delete
        ctx: MCP context

    Returns:
        JSON string with deleted block confirmation
    """
    if ctx:
        await ctx.info(f"Deleting block: {block_id}")

    try:
        result = await notion_handler.delete_block(block_id)

        if ctx:
            await ctx.info(f"Block deleted: {block_id}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to delete block: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def get_block_children(
    block_id: str,
    start_cursor: Optional[str] = None,
    page_size: int = 100,
    ctx: Context = None
) -> str:
    """
    Retrieve block children

    Args:
        block_id: The ID of the block
        start_cursor: Cursor for pagination
        page_size: Number of results per page (default: 100)
        ctx: MCP context

    Returns:
        JSON string with block children
    """
    if ctx:
        await ctx.info(f"Retrieving block children: {block_id}")

    try:
        result = await notion_handler.get_block_children(
            block_id=block_id,
            start_cursor=start_cursor,
            page_size=page_size
        )

        if ctx:
            children_count = len(result.get("results", []))
            await ctx.info(f"Retrieved {children_count} block children")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to retrieve block children: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def append_block_children(
    block_id: str,
    children: str,
    ctx: Context = None
) -> str:
    """
    Append block children

    Args:
        block_id: The ID of the parent block
        children: JSON string array of child blocks to append
        ctx: MCP context

    Returns:
        JSON string with appended blocks
    """
    if ctx:
        await ctx.info(f"Appending block children to: {block_id}")

    try:
        children_obj = json.loads(children)

        result = await notion_handler.append_block_children(
            block_id=block_id,
            children=children_obj
        )

        if ctx:
            children_count = len(result.get("results", []))
            await ctx.info(f"Appended {children_count} block children")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to append block children: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)
