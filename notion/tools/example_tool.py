"""
Example Tool for Notion MCP Server
"""

from mcp.server.fastmcp import Context


async def example_tool(query: str, ctx: Context) -> str:
    """
    An example tool - replace this with actual tool implementation

    Args:
        query: Example query parameter
        ctx: MCP context (injected)

    Returns:
        Tool result as string
    """
    # Log the request
    await ctx.info(f"Executing example_tool with query: {query}")

    # TODO: Implement actual tool logic
    # Example:
    # - Call external API
    # - Process data
    # - Return results

    return f"Example tool executed with query: {query}"
