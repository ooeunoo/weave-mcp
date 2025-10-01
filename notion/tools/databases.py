"""
Notion Databases Tools
"""

from mcp.server.fastmcp import Context
from typing import Optional
import json
from notion.handlers.notion_handler import NotionHandler

notion_handler = NotionHandler()


async def create_database(
    parent: str,
    title: str,
    properties: str,
    icon: Optional[str] = None,
    cover: Optional[str] = None,
    ctx: Context = None
) -> str:
    """
    Create a database

    Args:
        parent: JSON string of parent (e.g. {"type": "page_id", "page_id": "xxx"})
        title: Title for the database
        properties: JSON string of database properties schema
        icon: Optional icon JSON string
        cover: Optional cover JSON string
        ctx: MCP context

    Returns:
        JSON string with created database
    """
    if ctx:
        await ctx.info(f"Creating database: {title}")

    try:
        parent_obj = json.loads(parent)
        properties_obj = json.loads(properties)
        title_obj = [{"type": "text", "text": {"content": title}}]

        kwargs = {}
        if icon:
            kwargs["icon"] = json.loads(icon)
        if cover:
            kwargs["cover"] = json.loads(cover)

        result = await notion_handler.create_database(
            parent=parent_obj,
            title=title_obj,
            properties=properties_obj,
            **kwargs
        )

        if ctx:
            await ctx.info(f"Database created: {result.get('id')}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to create database: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def get_database(database_id: str, ctx: Context = None) -> str:
    """
    Retrieve a database

    Args:
        database_id: The ID of the database
        ctx: MCP context

    Returns:
        JSON string with database details
    """
    if ctx:
        await ctx.info(f"Retrieving database: {database_id}")

    try:
        result = await notion_handler.get_database(database_id)

        if ctx:
            await ctx.info(f"Database retrieved: {database_id}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to retrieve database: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def update_database(
    database_id: str,
    title: Optional[str] = None,
    properties: Optional[str] = None,
    icon: Optional[str] = None,
    cover: Optional[str] = None,
    ctx: Context = None
) -> str:
    """
    Update a database

    Args:
        database_id: The ID of the database
        title: Optional new title
        properties: Optional JSON string of updated properties schema
        icon: Optional icon JSON string
        cover: Optional cover JSON string
        ctx: MCP context

    Returns:
        JSON string with updated database
    """
    if ctx:
        await ctx.info(f"Updating database: {database_id}")

    try:
        kwargs = {}
        if title:
            kwargs["title"] = [{"type": "text", "text": {"content": title}}]
        if properties:
            kwargs["properties"] = json.loads(properties)
        if icon:
            kwargs["icon"] = json.loads(icon)
        if cover:
            kwargs["cover"] = json.loads(cover)

        result = await notion_handler.update_database(database_id, **kwargs)

        if ctx:
            await ctx.info(f"Database updated: {database_id}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to update database: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def query_database(
    database_id: str,
    filter: Optional[str] = None,
    sorts: Optional[str] = None,
    start_cursor: Optional[str] = None,
    page_size: int = 100,
    ctx: Context = None
) -> str:
    """
    Query a database

    Args:
        database_id: The ID of the database to query
        filter: Optional JSON string of filter conditions
        sorts: Optional JSON string of sort conditions
        start_cursor: Cursor for pagination
        page_size: Number of results per page (default: 100)
        ctx: MCP context

    Returns:
        JSON string with query results
    """
    if ctx:
        await ctx.info(f"Querying database: {database_id}")

    try:
        filter_obj = json.loads(filter) if filter else None
        sorts_obj = json.loads(sorts) if sorts else None

        result = await notion_handler.query_database(
            database_id=database_id,
            filter=filter_obj,
            sorts=sorts_obj,
            start_cursor=start_cursor,
            page_size=page_size
        )

        if ctx:
            result_count = len(result.get("results", []))
            await ctx.info(f"Database query returned {result_count} results")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to query database: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)
