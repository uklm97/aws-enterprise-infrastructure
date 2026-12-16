# 🧪 Local Testing Guide

## Overview

This guide explains how to run comprehensive tests locally without requiring AWS access. All tests use moto for mocking AWS services.

## Setup

### Install Test Dependencies

```bash
pip install -r requirements-dev.txt
```

### Environment Setup

```bash
# Create .env file for test configuration
cat > .env.test <<EOF
AWS_ACCESS_KEY_ID=testing
AWS_SECRET_ACCESS_KEY=testing
AWS_DEFAULT_REGION=us-east-1
EOF

export $(cat .env.test | xargs)
```

## Running Tests

### Run All Tests

```bash
pytest tests/ -v
```

### Run Specific Test Files

```bash
pytest tests/test_eks_manager.py -v
pytest tests/test_ecr_manager.py -v
pytest tests/test_kubernetes_manager.py -v
```

### Run with Coverage

```bash
pytest tests/ --cov=python --cov-report=html --cov-report=term-missing
```

### Run Tests in Parallel

```bash
pip install pytest-xdist
pytest tests/ -n 4 -v
```

## Test Structure

### Directory Layout

```
tests/
├── conftest.py                    # Shared fixtures
├── test_eks_manager.py           # EKS tests
├── test_ecr_manager.py           # ECR tests
├── test_kubernetes_manager.py    # K8s tests
└── test_prometheus_manager.py    # Monitoring tests
```

## Writing Tests

### Basic Test

```python
import pytest
from unittest.mock import patch

class TestModule:
    def setup_method(self):
        self.manager = MyManager()

    def test_initialization(self):
        assert self.manager is not None
```

## Coverage Target

- Overall: 80%+
- EKS Manager: 85%+
- ECR Manager: 85%+

## Best Practices

1. Use fixtures for setup
2. Mock external services
3. Test edge cases
4. Use clear test names
5. Keep tests independent
