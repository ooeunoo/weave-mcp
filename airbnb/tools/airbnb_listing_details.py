"""
Airbnb Listing Details Tool - Exact port from TypeScript implementation
"""

from mcp.server.fastmcp import Context
from typing import Optional
import httpx
from bs4 import BeautifulSoup
import json
from airbnb.utils.helpers import clean_object, pick_by_schema, flatten_arrays_in_object


async def airbnb_listing_details(
    id: str,
    checkin: Optional[str] = None,
    checkout: Optional[str] = None,
    adults: Optional[int] = None,
    children: Optional[int] = None,
    infants: Optional[int] = None,
    pets: Optional[int] = None,
    ignoreRobotsText: Optional[bool] = None,
    ctx: Context = None
) -> str:
    """
    Get detailed information about a specific Airbnb listing. Provide direct links to the user

    Args:
        id: The Airbnb listing ID
        checkin: Check-in date (YYYY-MM-DD)
        checkout: Check-out date (YYYY-MM-DD)
        adults: Number of adults
        children: Number of children
        infants: Number of infants
        pets: Number of pets
        ignoreRobotsText: Ignore robots.txt rules for this request
        ctx: MCP context

    Returns:
        JSON string with listing details
    """
    # Default values (matching TS implementation)
    adults = adults if adults is not None else 1
    children = children if children is not None else 0
    infants = infants if infants is not None else 0
    pets = pets if pets is not None else 0
    ignoreRobotsText = ignoreRobotsText if ignoreRobotsText is not None else False

    # Build listing URL - exact match to TS: /rooms/${id}
    BASE_URL = "https://www.airbnb.com"
    listing_url = f"{BASE_URL}/rooms/{id}"
    params = []

    # Add query parameters
    if checkin:
        params.append(f"check_in={checkin}")
    if checkout:
        params.append(f"check_out={checkout}")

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

    # Build final URL
    if params:
        listing_url += "?" + "&".join(params)

    # Schema for filtering sections - exact match to TS
    allow_section_schema = {
        "LOCATION_DEFAULT": {
            "lat": True,
            "lng": True,
            "subtitle": True,
            "title": True
        },
        "POLICIES_DEFAULT": {
            "title": True,
            "houseRulesSections": {
                "title": True,
                "items": {
                    "title": True
                }
            }
        },
        "HIGHLIGHTS_DEFAULT": {
            "highlights": {
                "title": True
            }
        },
        "DESCRIPTION_DEFAULT": {
            "htmlDescription": {
                "htmlText": True
            }
        },
        "AMENITIES_DEFAULT": {
            "title": True,
            "seeAllAmenitiesGroups": {
                "title": True,
                "amenities": {
                    "title": True
                }
            }
        },
    }

    try:
        if ctx:
            await ctx.info(f"Fetching listing details: {id}, checkin: {checkin}, checkout: {checkout}, adults: {adults}, children: {children}")

        # Fetch with exact headers from TS
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(
                listing_url,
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

        details = []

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
            sections = client_data["data"]["presentation"]["stayProductDetailPage"]["sections"]["sections"]

            # Clean each section
            for section in sections:
                clean_object(section)

            # Process sections - exact TS logic
            # Filter sections that have schema defined
            for section in sections:
                section_id = section.get("sectionId")
                if section_id in allow_section_schema:
                    # Apply schema filtering to section.section
                    section_data = section.get("section", {})
                    filtered_section = pick_by_schema(section_data, allow_section_schema[section_id])
                    # Flatten arrays
                    flattened_section = flatten_arrays_in_object(filtered_section)

                    # Add section with id
                    details.append({
                        "id": section_id,
                        **flattened_section
                    })

            if ctx:
                sections_found = len(details)
                await ctx.info(f"Listing details fetched successfully: {id}, sections found: {sections_found}")

        except Exception as parse_error:
            if ctx:
                await ctx.error(f"Failed to parse listing details: {str(parse_error)}")

            return json.dumps({
                "error": "Failed to parse listing details from Airbnb. The page structure may have changed.",
                "details": str(parse_error),
                "listingUrl": listing_url
            }, indent=2)

        # Return results - exact TS format
        return json.dumps({
            "listingUrl": listing_url,
            "details": details
        }, indent=2, ensure_ascii=False)

    except Exception as error:
        if ctx:
            await ctx.error(f"Listing details request failed: {str(error)}")

        return json.dumps({
            "error": str(error),
            "listingUrl": listing_url,
            "timestamp": ""  # Could add timestamp if needed
        }, indent=2)
