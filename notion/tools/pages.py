"""
Notion Pages Tools
"""

from mcp.server.fastmcp import Context
from typing import Optional
import json
from notion.handlers.notion_handler import NotionHandler

notion_handler = NotionHandler()


async def create_page(
    parent: str,
    properties: str,
    children: Optional[str] = None,
    icon: Optional[str] = None,
    cover: Optional[str] = None,
    ctx: Context = None
) -> str:
    """
    Create a page

    Args:
        parent: JSON string of parent (e.g. {"type": "database_id", "database_id": "xxx"} or {"type": "page_id", "page_id": "xxx"})
        properties: JSON string of page properties
        children: Optional JSON string array of child blocks
        icon: Optional icon JSON string
        cover: Optional cover JSON string
        ctx: MCP context

    Returns:
        JSON string with created page
    """
    if ctx:
        await ctx.info("Creating page")

    try:
        parent_obj = json.loads(parent)
        properties_obj = json.loads(properties)

        kwargs = {}
        if children:
            kwargs["children"] = json.loads(children)
        if icon:
            kwargs["icon"] = json.loads(icon)
        if cover:
            kwargs["cover"] = json.loads(cover)

        result = await notion_handler.create_page(
            parent=parent_obj,
            properties=properties_obj,
            **kwargs
        )

        if ctx:
            await ctx.info(f"Page created: {result.get('id')}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to create page: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def get_page(
    page_id: str,
    filter_properties: Optional[str] = None,
    ctx: Context = None
) -> str:
    """
    Retrieve a page

    Args:
        page_id: The ID of the page
        filter_properties: Optional comma-separated list of property IDs to retrieve
        ctx: MCP context

    Returns:
        JSON string with page details
    """
    if ctx:
        await ctx.info(f"Retrieving page: {page_id}")

    try:
        filter_props = filter_properties.split(",") if filter_properties else None

        result = await notion_handler.get_page(
            page_id=page_id,
            filter_properties=filter_props
        )

        if ctx:
            await ctx.info(f"Page retrieved: {page_id}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to retrieve page: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def update_page(
    page_id: str,
    properties: Optional[str] = None,
    icon: Optional[str] = None,
    cover: Optional[str] = None,
    archived: Optional[bool] = None,
    ctx: Context = None
) -> str:
    """
    Update page properties

    Args:
        page_id: The ID of the page
        properties: Optional JSON string of updated properties
        icon: Optional icon JSON string
        cover: Optional cover JSON string
        archived: Optional boolean to archive/unarchive the page
        ctx: MCP context

    Returns:
        JSON string with updated page
    """
    if ctx:
        await ctx.info(f"Updating page: {page_id}")

    try:
        kwargs = {}
        if properties:
            kwargs["properties"] = json.loads(properties)
        if icon:
            kwargs["icon"] = json.loads(icon)
        if cover:
            kwargs["cover"] = json.loads(cover)
        if archived is not None:
            kwargs["archived"] = archived

        result = await notion_handler.update_page(page_id=page_id, **kwargs)

        if ctx:
            await ctx.info(f"Page updated: {page_id}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to update page: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def get_page_property(
    page_id: str,
    property_id: str,
    start_cursor: Optional[str] = None,
    page_size: int = 100,
    ctx: Context = None
) -> str:
    """
    Retrieve a page property item

    Args:
        page_id: The ID of the page
        property_id: The ID of the property
        start_cursor: Cursor for pagination
        page_size: Number of results per page (default: 100)
        ctx: MCP context

    Returns:
        JSON string with property details
    """
    if ctx:
        await ctx.info(f"Retrieving page property: {page_id}/{property_id}")

    try:
        result = await notion_handler.get_page_property(
            page_id=page_id,
            property_id=property_id,
            start_cursor=start_cursor,
            page_size=page_size
        )

        if ctx:
            await ctx.info(f"Page property retrieved: {page_id}/{property_id}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to retrieve page property: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)
