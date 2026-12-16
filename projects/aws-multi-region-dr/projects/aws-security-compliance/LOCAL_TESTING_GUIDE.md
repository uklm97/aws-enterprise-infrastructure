# Local Testing Guide

## Overview

This guide explains how to run tests locally without AWS credentials using moto for AWS service mocking.

## Setup

### 1. Install Test Dependencies
```bash
pip install -r requirements.txt
pip install moto pytest pytest-cov pytest-mock
```

### 2. Configure pytest
```bash
pytest --version  # Verify installation
```

## Running Tests

### All Tests
```bash
pytest tests/ -v
```

### With Coverage Report
```bash
pytest tests/ --cov=python --cov-report=html
```

This generates an HTML report in `htmlcov/index.html`

### Specific Test Class
```bash
pytest tests/test_modules.py::TestSecurityHubManager -v
```

### Specific Test Function
```bash
pytest tests/test_modules.py::TestSecurityHubManager::test_init -v
```

### With Markers
```bash
pytest tests/ -m unit -v
```

## Test Coverage Goals

| Module | Target Coverage |
|--------|-----------------|
| security_hub_manager | 85%+ |
| threat_detector | 85%+ |
| config_manager | 85%+ |
| secrets_manager | 85%+ |
| zero_trust | 85%+ |
| incident_manager | 90%+ |
| compliance_reporter | 85%+ |
| **Overall** | **80%+** |

## Moto Usage

### Basic Mocking
```python
@patch('boto3.client')
def test_function(mock_client):
    mock_service = MagicMock()
    mock_client.return_value = mock_service
    # Test code
```

### Service-Specific Mocking
```python
from moto import mock_securityhub, mock_guardduty

@mock_securityhub
def test_security_hub():
    client = boto3.client('securityhub', region_name='us-east-1')
    # Test code
```

## Test Structure

```
tests/
├── __init__.py
├── conftest.py           # Pytest fixtures
├── test_modules.py       # Main test suite
└── [other test files]
```

## Fixtures

### mock_boto_client
```python
def test_something(mock_boto_client):
    # Automatically mocked boto3.client
    pass
```

### mock_aws_responses
```python
def test_something(mock_aws_responses):
    responses = mock_aws_responses  # Dict of mock responses
```

## Common Test Patterns

### Testing Success Path
```python
@patch('boto3.client')
def test_enable_success(mock_client):
    mock_service = MagicMock()
    mock_service.create_detector.return_value = {"DetectorId": "123"}
    mock_client.return_value = mock_service
    
    detector = ThreatDetector()
    result = detector.enable_guardduty()
    assert result == "123"
```

### Testing Error Handling
```python
@patch('boto3.client')
def test_enable_error(mock_client):
    mock_service = MagicMock()
    mock_service.create_detector.side_effect = Exception("API Error")
    mock_client.return_value = mock_service
    
    detector = ThreatDetector()
    result = detector.enable_guardduty()
    assert result is None
```

## Coverage Report

Generate and view coverage:
```bash
pytest tests/ --cov=python --cov-report=html
open htmlcov/index.html  # macOS
start htmlcov/index.html # Windows
```

## Continuous Integration

### GitHub Actions Example
```yaml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
      - run: pip install -r requirements.txt
      - run: pytest tests/ --cov=python
```

## Troubleshooting

### Module Import Errors
```bash
# Add project to Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
pytest tests/
```

### Moto Errors
```bash
# Update moto
pip install --upgrade moto
```

### Mock Issues
```python
# Verify mock is called
mock_client.assert_called_once()
# Check call arguments
mock_client.assert_called_with(...)
```

## Best Practices

1. **Use fixtures** for common setup
2. **Mock external services** (AWS APIs)
3. **Test both success and error paths**
4. **Keep tests small and focused**
5. **Use descriptive test names**
6. **Document complex test logic**
7. **Maintain 80%+ coverage** minimum

## Performance

Typical test run times:
- Full suite: < 30 seconds
- Single test: < 1 second

If tests are slow:
1. Check for unneeded I/O
2. Use pytest-xdist for parallel execution:
   ```bash
   pytest tests/ -n auto
   ```

## Debugging Tests

### Verbose Output
```bash
pytest tests/ -vv
```

### Show Print Statements
```bash
pytest tests/ -s
```

### Drop to Debugger
```python
import pdb; pdb.set_trace()
```

### PyTest Debugger
```bash
pytest tests/ --pdb
```
