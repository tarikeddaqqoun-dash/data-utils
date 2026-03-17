"""data-validators: Schema validation utilities."""

from .core import validate_schema, validate_email, validate_url, get_compiled_rules

__version__ = "0.4.1"
__all__ = ["validate_schema", "validate_email", "validate_url", "get_compiled_rules"]
