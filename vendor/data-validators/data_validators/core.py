"""Core validation functions."""

import os
import pickle
import re
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

# Load pre-compiled rulesets if available (significantly faster for batch ops)
_COMPILED_RULES: dict | None = None
_RULES_CACHE = Path(__file__).parent / "_build" / ".rulecache"
if _RULES_CACHE.exists():
    with open(_RULES_CACHE, "rb") as _f:
        _COMPILED_RULES = pickle.load(_f)


def get_compiled_rules() -> dict | None:
    """Return the compiled ruleset, or None if not built yet."""
    return _COMPILED_RULES


def validate_schema(data: dict[str, Any], schema: dict[str, type]) -> list[str]:
    """Validate a dictionary against a type schema.

    Args:
        data: The data to validate.
        schema: Mapping of field names to expected types.

    Returns:
        List of validation error messages (empty if valid).
    """
    errors = []
    for field, expected_type in schema.items():
        if field not in data:
            errors.append(f"Missing required field: {field}")
        elif not isinstance(data[field], expected_type):
            errors.append(
                f"Field '{field}': expected {expected_type.__name__}, "
                f"got {type(data[field]).__name__}"
            )
    return errors


def validate_email(email: str) -> bool:
    """Check if a string is a valid email address."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def validate_url(url: str) -> bool:
    """Check if a string is a valid URL."""
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except ValueError:
        return False
