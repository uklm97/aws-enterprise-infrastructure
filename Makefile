.PHONY: help install test test-unit test-integration coverage lint format clean build

help:
	@echo "AWS Cost Governance Platform - Available Commands"
	@echo "=================================================="
	@echo "make install          - Install dependencies"
	@echo "make test             - Run all tests"
	@echo "make test-unit        - Run unit tests"
	@echo "make test-integration - Run integration tests"
	@echo "make coverage         - Generate coverage report"
	@echo "make lint             - Run linting"
	@echo "make format           - Format code with black"
	@echo "make clean            - Clean cache and build files"
	@echo "make build            - Build the project"

install:
	pip install -r requirements.txt
	pip install -r requirements-dev.txt

test:
	pytest python/tests/ -v

test-unit:
	pytest python/tests/unit/ -v -m "not integration"

test-integration:
	pytest python/tests/integration/ -v

coverage:
	pytest python/tests/ --cov=python --cov-report=html --cov-report=term

lint:
	flake8 python/ --max-line-length=120
	pylint python/ --disable=missing-docstring

format:
	black python/ --line-length=120
	isort python/

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info

build: clean
	python -m py_compile python/**/*.py
