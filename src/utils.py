"""Shared utility functions for data processing."""

import json
import os
from pathlib import Path
from typing import Any, Optional, cast


def load_json(path: str | Path) -> dict[str, Any]:
    """Load and parse a JSON file.

    Args:
        path: Path to the JSON file.

    Returns:
        Parsed JSON content as a dictionary.

    Raises:
        FileNotFoundError: If the file does not exist.
        json.JSONDecodeError: If the file contains invalid JSON.
    """
    with open(path) as f:
        return cast(dict[str, Any], json.load(f))


def get_cache_path(namespace: str, key: str) -> Path:
    """Build a path to a cache file.

    Args:
        namespace: Cache namespace (e.g., 'users', 'sessions').
        key: Cache key (e.g., user ID).

    Returns:
        Absolute path to the cache file.
    """
    base = Path(os.environ.get("CACHE_DIR", "/tmp/cache"))
    return base / namespace / f"{key}.json"


def read_cached(namespace: str, key: str) -> Optional[dict[str, Any]]:
    """Read a value from the file cache.

    Returns None if the key doesn't exist.
    """
    path = get_cache_path(namespace, key)
    if path.exists():
        return load_json(path)
    return None


def process_batch(
    items: list[dict[str, Any]],
    *,
    status_filter: str = "active",
) -> list[dict[str, Any]]:
    """Filter and transform a batch of items.

    Args:
        items: List of item dictionaries.
        status_filter: Only include items with this status.

    Returns:
        List of processed item dictionaries.
    """
    return [
        {
            "id": item["id"],
            "processed": True,
            "timestamp": item.get("created_at"),
        }
        for item in items
        if item.get("status") == status_filter
    ]
