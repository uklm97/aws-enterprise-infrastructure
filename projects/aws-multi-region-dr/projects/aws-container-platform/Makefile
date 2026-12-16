.PHONY: help install test test-cov lint format clean docs

help:
	@echo "AWS Container & Kubernetes Platform - Makefile"
	@echo ""
	@echo "Available targets:"
	@echo "  install       - Install dependencies"
	@echo "  test          - Run all tests"
	@echo "  test-cov      - Run tests with coverage report"
	@echo "  lint          - Run code linting checks"
	@echo "  format        - Format code with black and isort"
	@echo "  clean         - Remove build artifacts"
	@echo "  docs          - Generate documentation"
	@echo "  deploy-plan   - Terraform plan deployment"
	@echo "  deploy        - Terraform apply deployment"

install:
	@echo "Installing dependencies..."
	pip install -r requirements.txt
	pip install -r requirements-dev.txt

test:
	@echo "Running tests..."
	pytest tests/ -v

test-cov:
	@echo "Running tests with coverage..."
	pytest tests/ -v --cov=python --cov-report=html --cov-report=term-missing
	@echo "Coverage report generated in htmlcov/index.html"

lint:
	@echo "Running linting checks..."
	flake8 python/ tests/
	pylint python/

format:
	@echo "Formatting code..."
	black python/ tests/
	isort python/ tests/

clean:
	@echo "Cleaning build artifacts..."
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build/ dist/ htmlcov/

docs:
	@echo "Documentation available in docs/"
	@echo "Main documentation files:"
	@echo "  - docs/QUICK_START.md"
	@echo "  - docs/ARCHITECTURE.md"
	@echo "  - docs/DEPLOYMENT_GUIDE.md"
	@echo "  - docs/LOCAL_TESTING_GUIDE.md"
	@echo "  - docs/SECURITY_HARDENING_GUIDE.md"

deploy-plan:
	@echo "Planning Terraform deployment..."
	cd terraform && terraform plan

deploy:
	@echo "Applying Terraform deployment..."
	cd terraform && terraform apply

.DEFAULT_GOAL := help
