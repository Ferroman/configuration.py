.PHONY: all lint format test unittests acceptance-tests examples build help

all: lint test examples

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

examples: ## Run every example in examples/
	cd examples/basic && ENV=development uv run python main.py
	cd examples/named-config && uv run python main.py
	cd examples/templates && LOG_FILE=/var/log/app.log uv run python main.py
	cd examples/shared-defaults && uv run python main.py

build: ## Build sdist and wheel into dist/
	uv build

help:
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)
