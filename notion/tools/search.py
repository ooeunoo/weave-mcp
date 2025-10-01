"""
Notion Search Tool
"""

from mcp.server.fastmcp import Context
from typing import Optional
import json
from notion.handlers.notion_handler import NotionHandler

notion_handler = NotionHandler()


async def search(
    query: Optional[str] = None,
    filter: Optional[str] = None,
    sort: Optional[str] = None,
    start_cursor: Optional[str] = None,
    page_size: int = 100,
    ctx: Context = None
) -> str:
    """
    Search by title

    Args:
        query: Optional search query string
        filter: Optional JSON string of filter (e.g. {"property": "object", "value": "page"})
        sort: Optional JSON string of sort (e.g. {"direction": "ascending", "timestamp": "last_edited_time"})
        start_cursor: Cursor for pagination
        page_size: Number of results per page (default: 100)
        ctx: MCP context

    Returns:
        JSON string with search results
    """
    if ctx:
        await ctx.info(f"Searching{f': {query}' if query else ''}")

    try:
        filter_obj = json.loads(filter) if filter else None
        sort_obj = json.loads(sort) if sort else None

        result = await notion_handler.search(
            query=query,
            filter=filter_obj,
            sort=sort_obj,
            start_cursor=start_cursor,
            page_size=page_size
        )

        if ctx:
            result_count = len(result.get("results", []))
            await ctx.info(f"Search returned {result_count} results")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to search: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)
