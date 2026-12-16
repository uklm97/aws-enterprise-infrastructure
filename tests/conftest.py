"""Pytest configuration and fixtures for DR & HA tests"""
import pytest
import logging
from moto import mock_aws
import boto3
import os

# Configure logging
logging.basicConfig(level=logging.INFO)


@pytest.fixture
def aws_credentials():
    """Provide fake AWS credentials for testing"""
    os.environ['AWS_ACCESS_KEY_ID'] = 'testing'
    os.environ['AWS_SECRET_ACCESS_KEY'] = 'testing'
    os.environ['AWS_SECURITY_TOKEN'] = 'testing'
    os.environ['AWS_SESSION_TOKEN'] = 'testing'
    os.environ['AWS_DEFAULT_REGION'] = 'us-east-1'
    yield


@pytest.fixture
def mock_aws_decorator(aws_credentials):
    """Provide mocked AWS environment"""
    with mock_aws():
        yield


@pytest.fixture
def primary_region():
    """Primary AWS region"""
    return "us-east-1"


@pytest.fixture
def secondary_region():
    """Secondary AWS region"""
    return "us-west-2"


@pytest.fixture
def dr_config(primary_region, secondary_region):
    """DR configuration dictionary"""
    return {
        "primary_region": primary_region,
        "secondary_region": secondary_region,
        "rto_minutes": 15,
        "rpo_minutes": 5,
    }


@pytest.fixture
def logger():
    """Test logger"""
    return logging.getLogger("test")
