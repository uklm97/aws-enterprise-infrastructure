# Local Testing Guide

Complete guide for testing the AWS CI/CD & DevOps Platform locally without AWS infrastructure.

## Overview

All Python modules use mocked AWS services for local testing.

## Setup

```bash
pip install -r requirements.txt
pip install pytest pytest-cov pytest-mock bandit safety
```

## Running Tests

```bash
# All tests with coverage
pytest -v --cov=python --cov-report=html --cov-report=term-missing

# Specific test file
pytest test_pipeline_manager.py -v

# Specific test function
pytest test_pipeline_manager.py::TestPipelineManager::test_create_pipeline -v

# Tests in parallel
pytest -n auto --dist loadscope
```

## Test Organization

```
tests/
├── conftest.py                      # Shared fixtures
├── test_pipeline_manager.py         # CodePipeline tests
├── test_build_automation.py         # CodeBuild tests  
├── test_deployment_manager.py       # CodeDeploy tests
├── test_monitoring_manager.py       # Monitoring tests
├── test_security_manager.py         # Security tests
└── test_manager.py                  # Test management tests
```

## Mock Fixtures

Fixtures defined in `conftest.py` provide mocked AWS clients:

- `mock_codepipeline_client` - Mocked CodePipeline
- `mock_codebuild_client` - Mocked CodeBuild
- `mock_codedeploy_client` - Mocked CodeDeploy  
- `mock_cloudwatch_client` - Mocked CloudWatch
- `mock_logs_client` - Mocked CloudWatch Logs
- `mock_sns_client` - Mocked SNS
- `mock_iam_client` - Mocked IAM
- `mock_s3_client` - Mocked S3
- `mock_sts_client` - Mocked STS

## Code Quality

```bash
# PEP8 style check
flake8 python/ --max-line-length=120

# Security scanning
bandit -r python/ -v

# Type checking
mypy python/ --ignore-missing-imports
```

## Terraform Validation

```bash
cd terraform

# Format check
terraform fmt -check

# Validate syntax
terraform validate

# Plan without applying
terraform plan -no-color > plan.txt
```

## Debugging

```bash
# Verbose output with print statements
pytest -v -s test_pipeline_manager.py

# Drop into debugger on failure
pytest --pdb test_pipeline_manager.py

# Generate HTML report
pytest --html=report.html --self-contained-html
```

## Test Coverage Goals

| Component          | Target | Current |
| ------------------ | ------- | ------- |
| pipeline_manager   | 90%+    | 85%     |
| build_automation   | 90%+    | 82%     |
| deployment_manager | 90%+    | 78%     |
| monitoring_manager | 85%+    | 75%     |
| security_manager   | 85%+    | 70%     |
| test_manager       | 90%+    | 80%     |

## Troubleshooting

**ImportError: No module named 'boto3'**
```bash
pip install -r requirements.txt
```

**Tests fail with AWS credentials error**
- Check that tests use `@patch('boto3.client')`
- Ensure mocks are properly configured

**Mock fixtures not available**
- Verify fixtures are in `conftest.py`
- Run `pytest --fixtures` to view available fixtures
