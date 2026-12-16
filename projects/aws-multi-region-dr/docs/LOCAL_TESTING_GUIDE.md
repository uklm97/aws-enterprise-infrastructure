# Local Testing Guide

## Overview

This guide explains how to run comprehensive local tests without AWS credentials.

## Why Local Testing?

- No AWS credentials needed
- Fast test execution
- Safe testing environment
- Full coverage of DR & HA scenarios
- Uses moto for AWS service mocking

## Setup

```bash
# Install test dependencies
pip install -r requirements.txt

# Verify moto installation
python -c "import moto; print(moto.__version__)"
```

## Run Tests

### All Tests
```bash
pytest -v
```

### Tests with Coverage
```bash
pytest --cov=python --cov-report=html --cov-report=term-missing
```

### Specific Test Module
```bash
pytest tests/test_dr_orchestrator.py -v
pytest tests/test_failover_manager.py -v
pytest tests/test_replication_manager.py -v
```

### Specific Test
```bash
pytest tests/test_dr_orchestrator.py::TestDROrchestrator::test_initiate_failover_success -v
```

## Test Coverage Report

```bash
# Generate HTML coverage report
pytest --cov=python --cov-report=html

# View report
open htmlcov/index.html  # macOS
# or
start htmlcov/index.html  # Windows
```

## Moto Mocking

The tests use moto to mock AWS services:

```python
from moto import mock_ec2, mock_rds
import boto3

@mock_ec2
@mock_rds
def test_my_function():
    # AWS calls are mocked here
    client = boto3.client('ec2', region_name='us-east-1')
    # Safe to call AWS APIs without real credentials
```

## Test Fixtures

Pytest fixtures available:

- `aws_credentials` - Fake AWS credentials
- `mock_aws` - Mocked AWS environment
- `primary_region` - Primary region (us-east-1)
- `secondary_region` - Secondary region (us-west-2)
- `dr_config` - DR configuration dictionary
- `logger` - Test logger

## Continuous Integration

Tests are designed for CI/CD pipeline integration:

```bash
# Run tests in CI mode
pytest --cov=python --cov-report=xml -v
```

## Troubleshooting

### Import Errors
```bash
# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

### Moto Issues
```bash
# Update moto
pip install --upgrade moto
```

### Test Failures
Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for solutions.

