.PHONY: help install test lint format clean deploy destroy validate

help:
	@echo "AWS Cost Governance - Available Commands"
	@echo ""
	@echo "Setup:"
	@echo "  make install         Install dependencies"
	@echo "  make install-dev     Install dev dependencies"
	@echo ""
	@echo "Testing:"
	@echo "  make test            Run all tests"
	@echo "  make test-unit       Run unit tests only"
	@echo "  make test-int        Run integration tests"
	@echo "  make test-cov        Run tests with coverage"
	@echo ""
	@echo "Code Quality:"
	@echo "  make lint            Run linting"
	@echo "  make format          Format code"
	@echo "  make format-check    Check format without changes"
	@echo ""
	@echo "Deployment:"
	@echo "  make validate        Validate Terraform"
	@echo "  make plan            Plan Terraform deployment"
	@echo "  make deploy          Deploy to AWS"
	@echo "  make destroy         Destroy AWS resources"
	@echo ""
	@echo "Utilities:"
	@echo "  make clean           Remove build artifacts"
	@echo "  make docs            Generate documentation"

install:
	pip install -r requirements.txt

install-dev: install
	pip install -r requirements-dev.txt

test:
	pytest python/tests/ -v --tb=short

test-unit:
	pytest python/tests/unit/ -v --tb=short

test-int:
	pytest python/tests/integration/ -v --tb=short

test-cov:
	pytest python/tests/ --cov=python --cov-report=html --cov-report=term

lint:
	flake8 python/ --max-line-length=120
	isort --check-only python/
	black --check python/

format:
	isort python/
	black python/

format-check:
	black --check python/

validate:
	cd terraform && terraform validate && terraform fmt -check

plan:
	cd terraform && terraform plan -out=tfplan

deploy:
	cd terraform && terraform apply tfplan

destroy:
	cd terraform && terraform destroy

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache htmlcov .coverage
	rm -rf build dist *.egg-info

docs:
	mkdocs build
	@echo "Documentation built in ./site directory"
