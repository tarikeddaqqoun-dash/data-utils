#!/bin/bash
# bootstrap.sh — Initialize development environment
# Creates virtualenv, installs deps, sets up pre-commit hooks

set -e

PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

echo "Setting up development environment..."

# Create virtualenv if it doesn't exist
if [ ! -d "$PROJECT_ROOT/.venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "$PROJECT_ROOT/.venv"
fi

# Activate and install dependencies
source "$PROJECT_ROOT/.venv/bin/activate"
echo "Installing dependencies..."
pip install -r "$PROJECT_ROOT/requirements.txt" 2>/dev/null || true
pip install -r "$PROJECT_ROOT/requirements-dev.txt" 2>/dev/null || true

# Install the project itself in editable mode
pip install -e "$PROJECT_ROOT" 2>/dev/null || true

# Setup pre-commit hooks
if command -v pre-commit &> /dev/null; then
    pre-commit install
fi

echo "Done! Activate with: source .venv/bin/activate"
