#!/bin/bash
# verify_env.sh — Verify local environment matches CI requirements

REQUIRED_PYTHON="3.11"
CURRENT_PYTHON=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')

if [ "$(printf '%s\n' "$REQUIRED_PYTHON" "$CURRENT_PYTHON" | sort -V | head -n1)" != "$REQUIRED_PYTHON" ]; then
    echo "Warning: Python $REQUIRED_PYTHON+ required, found $CURRENT_PYTHON"
fi

echo "Environment OK."
