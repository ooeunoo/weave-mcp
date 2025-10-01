"""
Notion API Handler

Handles all interactions with the Notion API using the official Notion SDK
"""

from typing import Dict, List, Optional, Any
from notion_client import Client, AsyncClient
import os


class NotionHandler:
    """Handle Notion API operations"""

    def __init__(self, auth_token: Optional[str] = None, notion_version: str = "2022-06-28"):
        """
        Initialize Notion handler

        Args:
            auth_token: Notion integration token (defaults to NOTION_TOKEN env var)
            notion_version: Notion API version (default: 2022-06-28)
        """
        token = auth_token or os.getenv("NOTION_TOKEN")
        if not token:
            raise ValueError("Notion token is required. Set NOTION_TOKEN environment variable or pass auth_token")

        # Use the specified API version to avoid deprecated endpoint warnings
        self.client = AsyncClient(auth=token, notion_version=notion_version)

    # Users
    async def get_user(self, user_id: str) -> Dict[str, Any]:
        """Retrieve a user by ID"""
        return await self.client.users.retrieve(user_id)

    async def list_users(self, start_cursor: Optional[str] = None, page_size: int = 100) -> Dict[str, Any]:
        """List all users"""
        params = {"page_size": page_size}
        if start_cursor:
            params["start_cursor"] = start_cursor
        return await self.client.users.list(**params)

    async def get_self(self) -> Dict[str, Any]:
        """Retrieve the bot user"""
        return await self.client.users.me()

    # Databases
    async def create_database(self, parent: Dict[str, Any], title: List[Dict[str, Any]], properties: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Create a database"""
        return await self.client.databases.create(
            parent=parent,
            title=title,
            properties=properties,
            **kwargs
        )

    async def get_database(self, database_id: str) -> Dict[str, Any]:
        """Retrieve a database"""
        return await self.client.databases.retrieve(database_id)

    async def update_database(self, database_id: str, **kwargs) -> Dict[str, Any]:
        """Update a database"""
        return await self.client.databases.update(database_id, **kwargs)

    async def query_database(
        self,
        database_id: str,
        filter: Optional[Dict[str, Any]] = None,
        sorts: Optional[List[Dict[str, Any]]] = None,
        start_cursor: Optional[str] = None,
        page_size: int = 100
    ) -> Dict[str, Any]:
        """Query a database"""
        params = {"database_id": database_id, "page_size": page_size}
        if filter:
            params["filter"] = filter
        if sorts:
            params["sorts"] = sorts
        if start_cursor:
            params["start_cursor"] = start_cursor
        return await self.client.databases.query(**params)

    # Pages
    async def create_page(self, parent: Dict[str, Any], properties: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Create a page"""
        return await self.client.pages.create(
            parent=parent,
            properties=properties,
            **kwargs
        )

    async def get_page(self, page_id: str, filter_properties: Optional[List[str]] = None) -> Dict[str, Any]:
        """Retrieve a page"""
        params = {"page_id": page_id}
        if filter_properties:
            params["filter_properties"] = filter_properties
        return await self.client.pages.retrieve(**params)

    async def update_page(self, page_id: str, properties: Optional[Dict[str, Any]] = None, **kwargs) -> Dict[str, Any]:
        """Update page properties"""
        params = {"page_id": page_id}
        if properties:
            params["properties"] = properties
        params.update(kwargs)
        return await self.client.pages.update(**params)

    async def get_page_property(self, page_id: str, property_id: str, start_cursor: Optional[str] = None, page_size: int = 100) -> Dict[str, Any]:
        """Retrieve a page property item"""
        params = {"page_id": page_id, "property_id": property_id, "page_size": page_size}
        if start_cursor:
            params["start_cursor"] = start_cursor
        return await self.client.pages.properties.retrieve(**params)

    # Blocks
    async def get_block(self, block_id: str) -> Dict[str, Any]:
        """Retrieve a block"""
        return await self.client.blocks.retrieve(block_id)

    async def update_block(self, block_id: str, **kwargs) -> Dict[str, Any]:
        """Update a block"""
        return await self.client.blocks.update(block_id, **kwargs)

    async def delete_block(self, block_id: str) -> Dict[str, Any]:
        """Delete a block"""
        return await self.client.blocks.delete(block_id)

    async def get_block_children(self, block_id: str, start_cursor: Optional[str] = None, page_size: int = 100) -> Dict[str, Any]:
        """Retrieve block children"""
        params = {"block_id": block_id, "page_size": page_size}
        if start_cursor:
            params["start_cursor"] = start_cursor
        return await self.client.blocks.children.list(**params)

    async def append_block_children(self, block_id: str, children: List[Dict[str, Any]], **kwargs) -> Dict[str, Any]:
        """Append block children"""
        return await self.client.blocks.children.append(
            block_id=block_id,
            children=children,
            **kwargs
        )

    # Comments
    async def get_comments(self, block_id: Optional[str] = None, start_cursor: Optional[str] = None, page_size: int = 100) -> Dict[str, Any]:
        """Retrieve comments"""
        params = {"page_size": page_size}
        if block_id:
            params["block_id"] = block_id
        if start_cursor:
            params["start_cursor"] = start_cursor
        return await self.client.comments.list(**params)

    async def create_comment(self, parent: Dict[str, Any], rich_text: List[Dict[str, Any]], **kwargs) -> Dict[str, Any]:
        """Create a comment"""
        return await self.client.comments.create(
            parent=parent,
            rich_text=rich_text,
            **kwargs
        )

    # Search
    async def search(
        self,
        query: Optional[str] = None,
        filter: Optional[Dict[str, Any]] = None,
        sort: Optional[Dict[str, str]] = None,
        start_cursor: Optional[str] = None,
        page_size: int = 100
    ) -> Dict[str, Any]:
        """Search by title"""
        params = {"page_size": page_size}
        if query:
            params["query"] = query
        if filter:
            params["filter"] = filter
        if sort:
            params["sort"] = sort
        if start_cursor:
            params["start_cursor"] = start_cursor
        return await self.client.search(**params)

    # File Uploads
    async def create_file_upload(
        self,
        mode: str,
        filename: str,
        content_type: str,
        number_of_parts: Optional[int] = None,
        external_url: Optional[str] = None
    ) -> Dict[str, Any]:
        """Create a file upload"""
        params = {
            "mode": mode,
            "filename": filename,
            "content_type": content_type
        }
        if number_of_parts:
            params["number_of_parts"] = number_of_parts
        if external_url:
            params["external_url"] = external_url
        return await self.client.file_uploads.create(**params)

    async def complete_file_upload(self, file_upload_id: str) -> Dict[str, Any]:
        """Complete a file upload"""
        return await self.client.file_uploads.complete(file_upload_id)

    async def get_file_upload(self, file_upload_id: str) -> Dict[str, Any]:
        """Retrieve a file upload"""
        return await self.client.file_uploads.retrieve(file_upload_id)

    async def list_file_uploads(
        self,
        status: Optional[str] = None,
        start_cursor: Optional[str] = None,
        page_size: int = 100
    ) -> Dict[str, Any]:
        """List all file uploads"""
        params = {"page_size": page_size}
        if status:
            params["status"] = status
        if start_cursor:
            params["start_cursor"] = start_cursor
        return await self.client.file_uploads.list(**params)

    async def send_file_upload(self, file_upload_id: str, file: Any, part_number: int) -> Dict[str, Any]:
        """Send a file upload part"""
        return await self.client.file_uploads.send(
            file_upload_id,
            file=file,
            part_number=part_number
        )
