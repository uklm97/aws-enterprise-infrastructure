"""Pytest configuration and fixtures"""

import pytest
import os
from unittest.mock import Mock, patch, MagicMock


# Set test environment
os.environ["ENVIRONMENT"] = "test"
os.environ["LOG_LEVEL"] = "DEBUG"


@pytest.fixture
def aws_credentials():
    """Fixture for AWS credentials"""
    os.environ["AWS_ACCESS_KEY_ID"] = "testing"
    os.environ["AWS_SECRET_ACCESS_KEY"] = "testing"
    os.environ["AWS_SECURITY_TOKEN"] = "testing"
    os.environ["AWS_SESSION_TOKEN"] = "testing"
    os.environ["AWS_DEFAULT_REGION"] = "us-east-1"


@pytest.fixture
def mock_aws_client(aws_credentials):
    """Fixture for mocked AWS client"""
    with patch("boto3.client") as mock_client:
        yield mock_client


@pytest.fixture
def test_config():
    """Fixture for test configuration"""
    return {
        "region": "us-east-1",
        "account_id": "123456789012",
        "environment": "test",
        "budget_name": "test-budget",
        "budget_amount": 1000.0,
    }


@pytest.fixture
def logger():
    """Fixture for logger"""
    from python.logger import setup_logger
    return setup_logger("test", level="DEBUG")
