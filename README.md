# data-utils

Shared data processing utilities for internal services. Provides configuration loading, input sanitization, caching, and batch processing helpers.

## Setup

```bash
make setup
```

This creates a virtual environment, installs dependencies, and sets up pre-commit hooks.

## Usage

```python
from src.utils import load_json, process_batch, read_cached

# Load a JSON config
config = load_json("config.json")

# Process a batch of items
results = process_batch(items, status_filter="active")

# Read from file cache
user = read_cached("users", "42")
```

### Validation (via vendored `data-validators`)

```python
from data_validators import validate_email, validate_url, validate_schema

validate_email("user@example.com")  # True
validate_url("https://example.com")  # True

errors = validate_schema(
    {"name": "Alice", "age": "thirty"},
    {"name": str, "age": int},
)
# ["Field 'age': expected int, got str"]
```

## Development

```bash
make test    # Run test suite with coverage
make lint    # Run flake8 + mypy
make fmt     # Format with black + isort
make clean   # Remove build artifacts
```

## Project Structure

```
├── Makefile                # Dev commands
├── scripts/
│   ├── bootstrap.sh        # Environment setup
│   └── verify_env.sh       # CI compatibility check
├── src/
│   └── utils.py            # Core utilities
├── tests/
│   └── test_utils.py       # Test suite
└── vendor/
    └── data-validators/    # Vendored validation library
```

## Requirements

- Python 3.11+
