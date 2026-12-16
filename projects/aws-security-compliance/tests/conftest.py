"""Pytest configuration and fixtures"""
import pytest
import logging
from unittest.mock import Mock, patch

logging.basicConfig(level=logging.DEBUG)


@pytest.fixture
def mock_boto_client():
    """Mock boto3 client for all AWS service calls"""
    with patch('boto3.client') as mock:
        yield mock


@pytest.fixture
def mock_aws_responses():
    """Provide mock AWS API responses"""
    return {
        'security_hub': {
            'findings': [{'Id': 'finding-1', 'SeverityLabel': 'HIGH'}]
        },
        'guardduty': {
            'detector': {'DetectorId': 'detector-123'}
        },
        'config': {
            'rules': [{'ConfigRuleName': 'rule-1', 'Compliance': {'ComplianceType': 'COMPLIANT'}}]
        }
    }
