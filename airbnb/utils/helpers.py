"""
Utility functions for Airbnb MCP Server
"""

from typing import Any, Dict, List, Union
import re


def clean_object(obj: Any) -> None:
    """
    Clean object by removing empty values and __typename fields

    Args:
        obj: Object to clean (modified in place)
    """
    if not isinstance(obj, dict):
        return

    keys_to_delete = []
    for key, value in obj.items():
        if not value or key == "__typename":
            keys_to_delete.append(key)
        elif isinstance(value, dict):
            clean_object(value)

    for key in keys_to_delete:
        del obj[key]


def pick_by_schema(obj: Any, schema: Dict[str, Any]) -> Any:
    """
    Pick fields from object based on schema

    Args:
        obj: Source object
        schema: Schema defining which fields to pick

    Returns:
        Filtered object
    """
    if not isinstance(obj, (dict, list)) or obj is None:
        return obj

    if isinstance(obj, list):
        return [pick_by_schema(item, schema) for item in obj]

    result = {}
    for key, rule in schema.items():
        if key in obj:
            if rule is True:
                result[key] = obj[key]
            elif isinstance(rule, dict):
                result[key] = pick_by_schema(obj[key], rule)

    return result


def flatten_arrays_in_object(input_data: Any, in_array: bool = False) -> Any:
    """
    Flatten arrays in object to string representation

    Args:
        input_data: Input data to flatten
        in_array: Whether we're currently processing inside an array

    Returns:
        Flattened data
    """
    if isinstance(input_data, list):
        flat_items = [flatten_arrays_in_object(item, True) for item in input_data]
        return ', '.join(str(item) for item in flat_items)
    elif isinstance(input_data, dict):
        if in_array:
            values = [flatten_arrays_in_object(value, True) for value in input_data.values()]
            return ': '.join(str(v) for v in values)
        else:
            result = {}
            for key, value in input_data.items():
                result[key] = flatten_arrays_in_object(value, False)
            return result
    else:
        return input_data


def extract_place_id(location: str) -> str:
    """
    Extract Google Maps Place ID from location if present

    Args:
        location: Location string

    Returns:
        Place ID if found, empty string otherwise
    """
    # Try to extract place ID from various formats
    match = re.search(r'ChIJ[\w-]+', location)
    return match.group(0) if match else ""


def build_url_params(params: Dict[str, Any]) -> str:
    """
    Build URL query parameters from dict

    Args:
        params: Parameters dict

    Returns:
        URL query string
    """
    param_list = []
    for key, value in params.items():
        if value is not None:
            if isinstance(value, bool):
                param_list.append(f"{key}={str(value).lower()}")
            else:
                param_list.append(f"{key}={value}")

    return '&'.join(param_list)
