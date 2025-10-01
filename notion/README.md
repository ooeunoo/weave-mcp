# Notion MCP Server

Notion workspace and page management

## Installation

```bash
pip install -r requirements.txt
```

## Environment Variables

```bash
# TODO: Add required environment variables
# export NOTION_API_KEY="your_api_key"
```

## Usage

Run the server with stdio transport:

```bash
python -m notion.server
```

## Project Structure

```
notion/
├── server.py           # Main server entry point
├── handlers/           # Custom request handlers
├── tools/              # MCP tools
│   ├── __init__.py    # Tool registration
│   └── example_tool.py
├── resources/          # MCP resources
│   ├── __init__.py    # Resource registration
│   └── example_resource.py
└── utils/              # Utility functions
```

## Available Tools

### example_tool

An example tool - replace this with actual tool implementation

**Parameters:**
- `query` (str): Example query parameter

**Returns:** Tool result as string

## Available Resources

### config://version

Returns the server version

## Development

### Adding a New Tool

1. Create a new file in `tools/` (e.g., `tools/my_tool.py`)
2. Define your tool function:
```python
async def my_tool(param: str, ctx: Context) -> str:
    await ctx.info(f"Executing my_tool with {param}")
    return "result"
```
3. Register in `tools/__init__.py`:
```python
from .my_tool import my_tool

def register_tools(mcp: FastMCP):
    mcp.tool()(my_tool)
```

### Adding a New Resource

1. Create a new file in `resources/` (e.g., `resources/my_resource.py`)
2. Define your resource function:
```python
def my_resource(id: str) -> dict:
    return {"id": id, "data": "..."}
```
3. Register in `resources/__init__.py`:
```python
from .my_resource import my_resource

def register_resources(mcp: FastMCP):
    mcp.resource("data://{id}")(my_resource)
```
