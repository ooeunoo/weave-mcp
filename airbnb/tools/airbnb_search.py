"""
Airbnb Search Tool - Exact port from TypeScript implementation
"""

from mcp.server.fastmcp import Context
from typing import Optional
import httpx
from bs4 import BeautifulSoup
import json
import base64
from urllib.parse import quote
from airbnb.utils.helpers import clean_object, pick_by_schema, flatten_arrays_in_object


async def airbnb_search(
    location: str,
    placeId: Optional[str] = None,
    checkin: Optional[str] = None,
    checkout: Optional[str] = None,
    adults: Optional[int] = None,
    children: Optional[int] = None,
    infants: Optional[int] = None,
    pets: Optional[int] = None,
    minPrice: Optional[int] = None,
    maxPrice: Optional[int] = None,
    cursor: Optional[str] = None,
    ignoreRobotsText: Optional[bool] = None,
    ctx: Context = None
) -> str:
    """
    Search for Airbnb listings with various filters and pagination. Provide direct links to the user

    Args:
        location: Location to search for (city, state, etc.)
        placeId: Google Maps Place ID (overrides the location parameter)
        checkin: Check-in date (YYYY-MM-DD)
        checkout: Check-out date (YYYY-MM-DD)
        adults: Number of adults
        children: Number of children
        infants: Number of infants
        pets: Number of pets
        minPrice: Minimum price for the stay
        maxPrice: Maximum price for the stay
        cursor: Base64-encoded string used for Pagination
        ignoreRobotsText: Ignore robots.txt rules for this request
        ctx: MCP context

    Returns:
        JSON string with search results
    """
    # Default values (matching TS implementation)
    adults = adults if adults is not None else 1
    children = children if children is not None else 0
    infants = infants if infants is not None else 0
    pets = pets if pets is not None else 0
    ignoreRobotsText = ignoreRobotsText if ignoreRobotsText is not None else False

    # Build search URL - exact match to TS: /s/${location}/homes
    BASE_URL = "https://www.airbnb.com"
    search_url = f"{BASE_URL}/s/{quote(location)}/homes"
    params = []

    # Add placeId
    if placeId:
        params.append(f"place_id={placeId}")

    # Add query parameters
    if checkin:
        params.append(f"checkin={checkin}")
    if checkout:
        params.append(f"checkout={checkout}")

    # Add guests - exact TS logic
    adults_int = int(adults)
    children_int = int(children)
    infants_int = int(infants)
    pets_int = int(pets)

    total_guests = adults_int + children_int
    if total_guests > 0:
        params.append(f"adults={adults_int}")
        params.append(f"children={children_int}")
        params.append(f"infants={infants_int}")
        params.append(f"pets={pets_int}")

    # Add price range
    if minPrice:
        params.append(f"price_min={minPrice}")
    if maxPrice:
        params.append(f"price_max={maxPrice}")

    # Add cursor for pagination
    if cursor:
        params.append(f"cursor={cursor}")

    # Build final URL
    if params:
        search_url += "?" + "&".join(params)

    # Schema for filtering results - exact match to TS
    allow_search_result_schema = {
        "demandStayListing": {
            "id": True,
            "description": True,
            "location": True,
        },
        "badges": {
            "text": True,
        },
        "structuredContent": {
            "mapCategoryInfo": {
                "body": True
            },
            "mapSecondaryLine": {
                "body": True
            },
            "primaryLine": {
                "body": True
            },
            "secondaryLine": {
                "body": True
            },
        },
        "avgRatingA11yLabel": True,
        "listingParamOverrides": True,
        "structuredDisplayPrice": {
            "primaryLine": {
                "accessibilityLabel": True,
            },
            "secondaryLine": {
                "accessibilityLabel": True,
            },
            "explanationData": {
                "title": True,
                "priceDetails": {
                    "items": {
                        "description": True,
                        "priceString": True
                    }
                }
            }
        },
    }

    try:
        if ctx:
            await ctx.info(f"Performing Airbnb search: {location}, checkin: {checkin}, checkout: {checkout}, adults: {adults}, children: {children}")

        # Fetch with exact headers from TS
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(
                search_url,
                headers={
                    "User-Agent": "ModelContextProtocol/1.0 (Autonomous; +https://github.com/modelcontextprotocol/servers)",
                    "Accept-Language": "en-US,en;q=0.9",
                    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
                    "Cache-Control": "no-cache",
                }
            )
            response.raise_for_status()

        html = response.text
        soup = BeautifulSoup(html, 'html.parser')

        stays_search_results = {}

        try:
            # Find script element - exact TS: $("#data-deferred-state-0").first()
            script_element = soup.find('script', id='data-deferred-state-0')

            if not script_element:
                raise Exception("Could not find data script element - page structure may have changed")

            script_content = script_element.string
            if not script_content:
                raise Exception("Data script element is empty")

            # Parse JSON - exact TS path: niobeClientData[0][1]
            parsed_data = json.loads(script_content)
            client_data = parsed_data["niobeClientData"][0][1]
            results = client_data["data"]["presentation"]["staysSearch"]["results"]

            # Clean object
            clean_object(results)

            # Process search results - exact TS logic
            search_results = results.get("searchResults", [])
            processed_results = []

            for result in search_results:
                # Apply schema filtering
                filtered_result = pick_by_schema(result, allow_search_result_schema)
                # Flatten arrays
                flattened_result = flatten_arrays_in_object(filtered_result)

                # Extract ID - exact TS: atob(result.demandStayListing.id).split(":")[1]
                try:
                    encoded_id = flattened_result.get("demandStayListing", {}).get("id", "")
                    if encoded_id:
                        decoded_id = base64.b64decode(encoded_id).decode('utf-8')
                        actual_id = decoded_id.split(":")[1] if ":" in decoded_id else decoded_id
                        flattened_result["id"] = actual_id
                        flattened_result["url"] = f"{BASE_URL}/rooms/{actual_id}"
                except:
                    pass

                processed_results.append(flattened_result)

            stays_search_results = {
                "searchResults": processed_results,
                "paginationInfo": results.get("paginationInfo", {})
            }

            if ctx:
                result_count = len(processed_results)
                await ctx.info(f"Search completed successfully: {result_count} results")

        except Exception as parse_error:
            if ctx:
                await ctx.error(f"Failed to parse search results: {str(parse_error)}")

            return json.dumps({
                "error": "Failed to parse search results from Airbnb. The page structure may have changed.",
                "details": str(parse_error),
                "searchUrl": search_url
            }, indent=2)

        # Return results - exact TS format
        return json.dumps({
            "searchUrl": search_url,
            **stays_search_results
        }, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Search request failed: {str(error)}")

        return json.dumps({
            "error": str(error),
            "searchUrl": search_url,
            "timestamp": ""  # Could add timestamp if needed
        }, indent=2)
