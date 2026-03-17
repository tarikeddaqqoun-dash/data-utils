.PHONY: setup test lint clean fmt help

PYTHON := .venv/bin/python
PYTEST := .venv/bin/pytest
SRC := src
TESTS := tests

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

setup: ## Set up development environment
	@bash scripts/bootstrap.sh

test: ## Run test suite
	$(PYTEST) $(TESTS) -v --tb=short --cov=$(SRC) --cov-report=term-missing

lint: ## Run linters
	$(PYTHON) -m flake8 $(SRC) --max-line-length=100
	$(PYTHON) -m mypy $(SRC) --strict

fmt: ## Format code
	$(PYTHON) -m black $(SRC) $(TESTS)
	$(PYTHON) -m isort $(SRC) $(TESTS)

clean: ## Remove build artifacts
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	rm -rf .pytest_cache .mypy_cache htmlcov .coverage
