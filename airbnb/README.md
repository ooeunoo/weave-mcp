# Airbnb MCP Server

Search Airbnb listings and get detailed property information through the Model Context Protocol.

## Features

- 🔍 Search Airbnb listings with advanced filters
- 🏠 Get detailed information about specific listings
- 📍 Filter by location, dates, guests, and price range
- 🔗 Direct links to listings

## Installation

```bash
cd mcp/airbnb
pip install -r requirements.txt
```

## Usage

Run the server with stdio transport:

```bash
python -m airbnb.server
```

## Available Tools

### airbnb_search

Search for Airbnb listings with various filters and pagination. Provide direct links to the user.

**Parameters:**
- `location` (string, **required**): Location to search
- `placeId` (string, optional): Google Maps Place ID
- `checkin` (string, optional): Check-in date (YYYY-MM-DD)
- `checkout` (string, optional): Check-out date (YYYY-MM-DD)
- `adults` (number, optional): Number of adults
- `children` (number, optional): Number of children
- `infants` (number, optional): Number of infants
- `pets` (number, optional): Number of pets
- `minPrice` (number, optional): Minimum price
- `maxPrice` (number, optional): Maximum price
- `cursor` (string, optional): Pagination cursor for next page
- `ignoreRobotsText` (boolean, optional): Ignore robots.txt rules

**Returns:** JSON with search results, pagination info, and direct listing URLs

**Example:**
```json
{
  "results": [
    {
      "id": "12345",
      "name": "Beautiful Apartment in Downtown",
      "url": "https://www.airbnb.com/rooms/12345",
      "price": "$120",
      "rating": 4.95,
      "reviewsCount": 120
    }
  ],
  "pagination": {
    "hasNextPage": true,
    "nextPageCursor": "abc123",
    "totalResults": 300
  }
}
```

### airbnb_listing_details

Get detailed information about a specific Airbnb listing. Provide direct links to the user.

**Parameters:**
- `id` (string, **required**): Airbnb listing ID
- `checkin` (string, optional): Check-in date (YYYY-MM-DD)
- `checkout` (string, optional): Check-out date (YYYY-MM-DD)
- `adults` (number, optional): Number of adults
- `children` (number, optional): Number of children
- `infants` (number, optional): Number of infants
- `pets` (number, optional): Number of pets
- `ignoreRobotsText` (boolean, optional): Ignore robots.txt rules

**Returns:** JSON with detailed listing information

**Example:**
```json
{
  "listing": {
    "id": "12345",
    "name": "Beautiful Apartment",
    "description": "...",
    "bedrooms": 2,
    "bathrooms": 1,
    "amenities": ["WiFi", "Kitchen", "Parking"],
    "price": "$120",
    "rating": 4.95,
    "images": ["https://..."]
  }
}
```

## Project Structure

```
airbnb/
├── server.py              # Main server entry point (stdio transport)
├── tools/                 # MCP tools
│   ├── __init__.py       # Tool registration
│   ├── airbnb_search.py  # Search listings
│   └── airbnb_listing_details.py  # Get listing details
├── utils/                 # Utility functions
│   ├── __init__.py
│   └── helpers.py        # Helper functions
├── resources/             # MCP resources (empty for this server)
└── handlers/              # Custom handlers (empty for this server)
```

## Environment Variables

No environment variables required. The server uses web scraping to fetch Airbnb data.

## Notes

- This server uses web scraping to fetch Airbnb data
- Results may vary based on Airbnb's HTML structure changes
- For production use, consider using Airbnb's official API if available
- Setting `ignoreRobotsText=true` may be necessary for reliable data retrieval

## Development

This server is built with [FastMCP](https://github.com/jlowin/fastmcp) and follows the MCP (Model Context Protocol) specification.
