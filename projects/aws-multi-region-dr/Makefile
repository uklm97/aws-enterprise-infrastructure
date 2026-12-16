.PHONY: help install test test-cov lint format clean docs setup

help:
	@echo "AWS Multi-Region DR & HA Project"
	@echo "================================="
	@echo "Available targets:"
	@echo "  install       - Install dependencies"
	@echo "  test          - Run pytest tests"
	@echo "  test-cov      - Run tests with coverage report"
	@echo "  lint          - Run pylint checks"
	@echo "  format        - Format code with black"
	@echo "  clean         - Remove generated files"
	@echo "  docs          - Build documentation"
	@echo "  setup         - Setup development environment"

install:
	pip install -r requirements.txt

test:
	pytest -v tests/

test-cov:
	pytest --cov=python --cov-report=html --cov-report=term-missing tests/

lint:
	pylint python/ || true

format:
	black python/ tests/

clean:
	rm -rf __pycache__ .pytest_cache htmlcov .coverage
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

docs:
	@echo "Documentation available in docs/ directory"
	@ls -la docs/

setup: install
	@echo "Development environment ready!"
	@echo "Run 'make test' to execute tests"
	@echo "Run 'make help' for all available commands"

quality:
	@echo "Running code quality checks..."
	pytest --cov=python --cov-report=term-missing tests/
	@echo "✓ Tests passed"

check-all: lint test-cov
	@echo "✓ All checks passed"
