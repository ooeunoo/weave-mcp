"""
Notion File Uploads Tools
"""

from mcp.server.fastmcp import Context
from typing import Optional
import json
from notion.handlers.notion_handler import NotionHandler

notion_handler = NotionHandler()


async def create_file_upload(
    mode: str,
    filename: str,
    content_type: str,
    number_of_parts: Optional[int] = None,
    external_url: Optional[str] = None,
    ctx: Context = None
) -> str:
    """
    Create a file upload

    Args:
        mode: Upload mode (e.g., "multipart" or "external")
        filename: Name of the file
        content_type: MIME type of the file
        number_of_parts: Number of parts for multipart upload (optional)
        external_url: External URL for external mode (optional)
        ctx: MCP context

    Returns:
        JSON string with file upload details
    """
    if ctx:
        await ctx.info(f"Creating file upload: {filename}")

    try:
        result = await notion_handler.create_file_upload(
            mode=mode,
            filename=filename,
            content_type=content_type,
            number_of_parts=number_of_parts,
            external_url=external_url
        )

        if ctx:
            await ctx.info(f"File upload created: {result.get('id')}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to create file upload: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def complete_file_upload(file_upload_id: str, ctx: Context = None) -> str:
    """
    Complete a file upload

    Args:
        file_upload_id: The ID of the file upload
        ctx: MCP context

    Returns:
        JSON string with completion details
    """
    if ctx:
        await ctx.info(f"Completing file upload: {file_upload_id}")

    try:
        result = await notion_handler.complete_file_upload(file_upload_id)

        if ctx:
            await ctx.info(f"File upload completed: {file_upload_id}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to complete file upload: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def get_file_upload(file_upload_id: str, ctx: Context = None) -> str:
    """
    Retrieve a file upload

    Args:
        file_upload_id: The ID of the file upload
        ctx: MCP context

    Returns:
        JSON string with file upload details
    """
    if ctx:
        await ctx.info(f"Retrieving file upload: {file_upload_id}")

    try:
        result = await notion_handler.get_file_upload(file_upload_id)

        if ctx:
            await ctx.info(f"File upload retrieved: {file_upload_id}")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to retrieve file upload: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)


async def list_file_uploads(
    status: Optional[str] = None,
    start_cursor: Optional[str] = None,
    page_size: int = 100,
    ctx: Context = None
) -> str:
    """
    List all file uploads

    Args:
        status: Optional filter by status (e.g., "pending", "completed")
        start_cursor: Cursor for pagination
        page_size: Number of results per page (default: 100)
        ctx: MCP context

    Returns:
        JSON string with list of file uploads
    """
    if ctx:
        await ctx.info("Listing file uploads")

    try:
        result = await notion_handler.list_file_uploads(
            status=status,
            start_cursor=start_cursor,
            page_size=page_size
        )

        if ctx:
            upload_count = len(result.get("results", []))
            await ctx.info(f"Listed {upload_count} file uploads")

        return json.dumps(result, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Failed to list file uploads: {str(error)}")

        return json.dumps({
            "error": str(error)
        }, indent=2)
