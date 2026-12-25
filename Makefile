.PHONY: all lint format test unittests acceptance-tests build help

all: lint test

lint: ## Check lint and formatting
	uv run ruff check .
	uv run ruff format --check .

format: ## Fix lint findings and reformat
	uv run ruff check --fix .
	uv run ruff format .

test: unittests acceptance-tests ## Run all tests

unittests: ## Run unit tests
	uv run pytest

acceptance-tests: ## Run acceptance tests
	uv run behave --tags=~@skip --format=progress configuration_py/tests/acceptance/

build: ## Build sdist and wheel into dist/
	uv build

help:
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)
