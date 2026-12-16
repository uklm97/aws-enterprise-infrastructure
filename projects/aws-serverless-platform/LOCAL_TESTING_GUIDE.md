# Local Testing Guide

Test the serverless platform locally without AWS deployment using moto mocking.

## Setup

```bash
# Install test dependencies
pip install pytest pytest-cov moto boto3

# Or use requirements.txt (already includes these)
pip install -r requirements.txt
```

## Running Tests

### Run All Tests
```bash
cd python
pytest tests/ -v
```

### Run with Coverage Report
```bash
pytest tests/ --cov=. --cov-report=html
# View report in htmlcov/index.html
```

### Run Specific Test
```bash
pytest tests/test_lambda_manager.py -v
pytest tests/test_lambda_manager.py::TestLambdaManager::test_list_functions -v
```

### Run Tests by Category
```bash
# Lambda tests only
pytest tests/test_lambda_manager.py -v

# DynamoDB tests only
pytest tests/test_dynamodb_manager.py -v

# All manager tests
pytest tests/test_*_manager.py -v
```

## Test Coverage Goals

| Component | Target | Current |
|-----------|--------|---------|
| Lambda Manager | 85% | - |
| DynamoDB Manager | 85% | - |
| SQS/SNS Manager | 85% | - |
| Step Functions Manager | 85% | - |
| API Gateway Manager | 85% | - |
| **Overall** | **80%+** | - |

## Test Organization

```
tests/
├── conftest.py                    # Pytest configuration, fixtures
├── test_lambda_manager.py         # Lambda tests
├── test_dynamodb_manager.py       # DynamoDB tests
├── test_sqs_sns_manager.py        # SQS/SNS tests
├── test_stepfunctions_manager.py  # Step Functions tests
├── test_api_gateway_manager.py    # API Gateway tests
└── integration/                   # Integration tests
    └── test_workflows.py          # End-to-end workflow tests
```

## Mocking AWS Services

### Understanding moto

moto mocks AWS API calls without hitting actual AWS services:

```python
from moto import mock_lambda, mock_dynamodb

@mock_lambda
@mock_dynamodb
def test_function():
    # This code runs against mocked AWS, not real AWS
    client = boto3.client('lambda', region_name='us-east-1')
    # Safe to test without credentials
```

### Fixtures in conftest.py

Pre-configured fixtures for common AWS services:

```python
# Lambda
@pytest.fixture
def lambda_client(): ...

# DynamoDB
@pytest.fixture
def dynamodb_client(): ...

# SQS
@pytest.fixture
def sqs_client(): ...

# SNS
@pytest.fixture
def sns_client(): ...

# API Gateway
@pytest.fixture
def api_gateway_client(): ...

# Step Functions
@pytest.fixture
def stepfunctions_client(): ...
```

## Writing Tests

### Example Test

```python
import pytest
from moto import mock_lambda, mock_iam
import boto3
from python.lambda.lambda_manager import LambdaManager

@pytest.fixture
@mock_lambda
@mock_iam
def lambda_manager():
    return LambdaManager(region="us-east-1")

class TestLambdaManager:
    @mock_lambda
    @mock_iam
    def test_list_functions(self, lambda_manager):
        """Test listing Lambda functions"""
        functions = lambda_manager.list_functions()
        assert isinstance(functions, list)
```

### Test Naming Convention

- File: `test_<component>.py`
- Class: `Test<Component>` or `Test<Component>Errors`
- Method: `test_<action>` or `test_<action>_<scenario>`

Examples:
- `test_create_table()`
- `test_create_table_duplicate()`
- `test_delete_non_existent_item()`

## Common Test Patterns

### Testing Success Case

```python
def test_create_lambda_function(lambda_manager):
    """Test creating Lambda function"""
    result = lambda_manager.create_function({...})
    assert result is not None
    assert "arn:aws:lambda:" in result
```

### Testing Error Handling

```python
def test_create_function_no_role(lambda_manager):
    """Test creating function without role"""
    result = lambda_manager.create_function({...})
    assert result is None  # Graceful failure
```

### Testing Verification

```python
def test_function_created(lambda_manager):
    """Test function exists after creation"""
    lambda_manager.create_function({...})
    functions = lambda_manager.list_functions()
    assert any(f["FunctionName"] == "test" for f in functions)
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
        with:
          python-version: '3.9'
      - run: pip install -r requirements.txt
      - run: pytest tests/ --cov
      - uses: codecov/codecov-action@v2
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Import errors | Ensure `python/` is in sys.path |
| Fixture not found | Check conftest.py is in tests/ |
| Mock not working | Ensure decorator before function def |
| State persists | Mocks should reset between tests |

## Performance Tips

- Use specific mocks, not `@mock_all`
- Reuse fixtures with proper scope
- Avoid unnecessary AWS calls in tests
- Use parametrize for multiple test cases

## Next Steps

1. Write tests for your code
2. Aim for 80%+ coverage
3. Run tests in CI/CD pipeline
4. Add integration tests
5. Document test scenarios

---

**See Also**: [TESTING_GUIDE.md](TESTING_GUIDE.md) for advanced testing
