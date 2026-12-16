# AWS Cost Governance - Testing Guide

## Test Structure

```
python/tests/
├── unit/                      # Unit tests
│   ├── test_budget_manager.py
│   ├── test_validators.py
│   └── ...
├── integration/               # Integration tests
│   ├── test_budget_integration.py
│   └── ...
├── conftest.py               # Pytest configuration
└── fixtures/                 # Test data and fixtures
```

## Running Tests Locally

### Unit Tests

```bash
# Run all unit tests
pytest python/tests/unit/ -v

# Run specific test file
pytest python/tests/unit/test_budget_manager.py -v

# Run specific test
pytest python/tests/unit/test_budget_manager.py::TestBudgetManager::test_init -v
```

### Integration Tests

```bash
# Run integration tests (requires AWS credentials)
pytest python/tests/integration/ -v

# Skip integration tests
pytest python/tests/unit/ -v

# Run only integration tests
pytest python/tests/integration/ -v
```

### Coverage Report

```bash
# Generate coverage report
pytest python/tests/ --cov=python --cov-report=html

# View coverage
open htmlcov/index.html
```

## Test Fixtures

### Mock AWS Services

```python
@pytest.fixture
def mock_aws_client():
    with patch('boto3.client') as mock:
        yield mock
```

### Test Configuration

```python
@pytest.fixture
def test_config():
    return {
        "region": "us-east-1",
        "account_id": "123456789012",
        "budget_name": "test-budget"
    }
```

## Writing Tests

### Unit Test Example

```python
@pytest.mark.unit
class TestBudgetManager:
    def test_create_budget(self):
        # Arrange
        manager = BudgetManager()
        
        # Act
        result = manager.create_cost_budget("test", 1000.0)
        
        # Assert
        assert result is True
```

### Mocking AWS Services

```python
def test_with_mock():
    with patch('python.budget.budget_manager.AWSClient') as mock_client:
        manager = BudgetManager()
        # Test with mocked AWS client
```

## Test Markers

```bash
# Run only unit tests
pytest -m unit

# Run only integration tests
pytest -m integration

# Skip slow tests
pytest -m "not slow"
```

## Continuous Integration

### GitHub Actions

Create `.github/workflows/tests.yml`:

```yaml
name: Tests
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - run: pip install -r requirements-dev.txt
      - run: pytest python/tests/unit/ -v
```

## Coverage Requirements

- Minimum coverage: 80%
- Critical paths: 100%
- Utility functions: 90%

## Best Practices

1. **Isolated Tests**: Each test should be independent
2. **Clear Names**: Use descriptive test names
3. **Mock External Calls**: Mock AWS API calls
4. **Test Data**: Use fixtures for consistent test data
5. **Error Cases**: Test both success and failure paths
6. **Performance**: Keep tests fast (< 1s per test)

## Troubleshooting Tests

### Import Errors

```bash
# Ensure package is in Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Or install in development mode
pip install -e .
```

### Mock Issues

```python
# Use correct path for patching
# Patch where it's used, not where it's defined
@patch('python.budget.budget_manager.AWSClient')
def test_function(mock_client):
    pass
```

### AWS Credential Issues

```bash
# Set test credentials
export AWS_ACCESS_KEY_ID=testing
export AWS_SECRET_ACCESS_KEY=testing
export AWS_DEFAULT_REGION=us-east-1
```

## Performance Testing

```bash
# Run with timing
pytest python/tests/ -v --durations=10

# Profile with pytest-benchmark
pytest python/tests/ --benchmark-only
```
