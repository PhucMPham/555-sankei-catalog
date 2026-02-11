.PHONY: install dev lint format type-check test test-cov test-unit test-integration clean help

# Default Python (use venv)
PYTHON := .venv/bin/python

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

# ============================================================================
# Installation (using uv for speed)
# ============================================================================

venv: ## Create virtual environment with uv
	uv venv

install: venv ## Install production dependencies
	uv pip install -e .

dev: venv ## Install dev dependencies (linting, testing, type-checking)
	uv pip install -e ".[dev]"

sync: ## Sync dependencies from lock file
	uv pip sync

# ============================================================================
# Code Quality
# ============================================================================

lint: ## Run ruff linter
	ruff check src tests

lint-fix: ## Run ruff linter with auto-fix
	ruff check src tests --fix

format: ## Format code with ruff
	ruff format src tests

format-check: ## Check code formatting without changes
	ruff format src tests --check

type-check: ## Run mypy type checker
	mypy src

check: lint format-check type-check ## Run all code quality checks

# ============================================================================
# Testing
# ============================================================================

test: ## Run all tests
	pytest

test-v: ## Run tests with verbose output
	pytest -vvv

test-cov: ## Run tests with coverage report
	pytest --cov=src --cov-report=term-missing --cov-report=html --cov-report=xml

test-unit: ## Run unit tests only
	pytest -m unit

test-integration: ## Run integration tests only
	pytest -m integration

test-fast: ## Run tests excluding slow ones
	pytest -m "not slow"

# ============================================================================
# Cleanup
# ============================================================================

clean: ## Clean build artifacts and caches
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	rm -rf .ruff_cache/
	rm -rf htmlcov/
	rm -f coverage.xml
	rm -f .coverage
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true

# ============================================================================
# Development
# ============================================================================

run: ## Run the CLI tool
	$(PYTHON) -m src.cli.main

shell: ## Start Python shell with project imports
	$(PYTHON) -c "from src import *; import code; code.interact(local=locals())"
