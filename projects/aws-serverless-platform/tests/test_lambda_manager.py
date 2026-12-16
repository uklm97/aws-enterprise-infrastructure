"""Tests for Lambda Manager"""

import pytest
import boto3
from moto import mock_lambda, mock_iam, mock_logs
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'python'))
from lambda.lambda_manager import LambdaManager


@pytest.fixture
@mock_lambda
@mock_iam
@mock_logs
def lambda_manager():
    """Create Lambda manager for testing"""
    iam = boto3.client("iam", region_name="us-east-1")
    iam.create_role(
        RoleName="test-lambda-role",
        AssumeRolePolicyDocument='{"Version": "2012-10-17","Statement": [{"Effect": "Allow","Principal": {"Service": "lambda.amazonaws.com"},"Action": "sts:AssumeRole"}]}'
    )
    logs = boto3.client("logs", region_name="us-east-1")
    logs.create_log_group(logGroupName="/aws/lambda/test")
    return LambdaManager(region="us-east-1")


class TestLambdaManager:
    """Test Lambda Manager"""

    @mock_lambda
    @mock_iam
    def test_create_lambda_role(self, lambda_manager):
        """Test creating Lambda IAM role"""
        result = lambda_manager.create_lambda_role("test-role")
        assert result is not None
        assert "arn:aws:iam::" in result

    @mock_lambda
    @mock_iam
    def test_list_functions(self, lambda_manager):
        """Test listing Lambda functions"""
        functions = lambda_manager.list_functions()
        assert isinstance(functions, list)

    @mock_lambda
    @mock_iam
    def test_delete_non_existent_function(self, lambda_manager):
        """Test deleting non-existent function"""
        result = lambda_manager.delete_function("non-existent")
        assert result is False
