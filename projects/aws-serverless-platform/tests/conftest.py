"""
Pytest configuration and fixtures for AWS Serverless Platform tests
"""

import pytest
import os
from moto import mock_lambda, mock_dynamodb, mock_sqs, mock_sns, mock_iam, mock_apigateway, mock_stepfunctions, mock_cloudwatch, mock_logs, mock_xray
import boto3


@pytest.fixture
def aws_credentials():
    """
    Mocked AWS credentials for testing
    """
    os.environ["AWS_ACCESS_KEY_ID"] = "testing"
    os.environ["AWS_SECRET_ACCESS_KEY"] = "testing"
    os.environ["AWS_SECURITY_TOKEN"] = "testing"
    os.environ["AWS_SESSION_TOKEN"] = "testing"
    os.environ["AWS_DEFAULT_REGION"] = "us-east-1"


@pytest.fixture
def lambda_context():
    """
    Mock AWS Lambda context
    """
    class LambdaContext:
        def __init__(self):
            self.function_name = "test-function"
            self.function_version = "$LATEST"
            self.invoked_function_arn = "arn:aws:lambda:us-east-1:123456789012:function:test-function"
            self.memory_limit_in_mb = 128
            self.aws_request_id = "test-request-id"
            self.log_group_name = "/aws/lambda/test-function"
            self.log_stream_name = "2021/01/01/[$LATEST]test"
            self.identity = None
            self.client_context = None

        def get_remaining_time_in_millis(self):
            return 300000

    return LambdaContext()


@pytest.fixture
@mock_lambda
@mock_iam
def lambda_client(aws_credentials):
    """
    Mocked Lambda client
    """
    # Create IAM role first
    iam = boto3.client("iam", region_name="us-east-1")
    iam.create_role(
        RoleName="test-lambda-role",
        AssumeRolePolicyDocument="""{
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Effect": "Allow",
                    "Principal": {"Service": "lambda.amazonaws.com"},
                    "Action": "sts:AssumeRole"
                }
            ]
        }""",
    )
    
    return boto3.client("lambda", region_name="us-east-1")


@pytest.fixture
@mock_dynamodb
def dynamodb_client(aws_credentials):
    """
    Mocked DynamoDB client
    """
    return boto3.client("dynamodb", region_name="us-east-1")


@pytest.fixture
@mock_sqs
def sqs_client(aws_credentials):
    """
    Mocked SQS client
    """
    return boto3.client("sqs", region_name="us-east-1")


@pytest.fixture
@mock_sns
def sns_client(aws_credentials):
    """
    Mocked SNS client
    """
    return boto3.client("sns", region_name="us-east-1")


@pytest.fixture
@mock_apigateway
def api_gateway_client(aws_credentials):
    """
    Mocked API Gateway client
    """
    return boto3.client("apigateway", region_name="us-east-1")


@pytest.fixture
@mock_stepfunctions
@mock_iam
def stepfunctions_client(aws_credentials):
    """
    Mocked Step Functions client
    """
    # Create IAM role first
    iam = boto3.client("iam", region_name="us-east-1")
    iam.create_role(
        RoleName="test-stepfunctions-role",
        AssumeRolePolicyDocument="""{
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Effect": "Allow",
                    "Principal": {"Service": "states.amazonaws.com"},
                    "Action": "sts:AssumeRole"
                }
            ]
        }""",
    )
    
    return boto3.client("stepfunctions", region_name="us-east-1")


@pytest.fixture
@mock_cloudwatch
def cloudwatch_client(aws_credentials):
    """
    Mocked CloudWatch client
    """
    return boto3.client("cloudwatch", region_name="us-east-1")


@pytest.fixture
@mock_logs
def logs_client(aws_credentials):
    """
    Mocked CloudWatch Logs client
    """
    return boto3.client("logs", region_name="us-east-1")


@pytest.fixture
def test_region():
    """
    Test AWS region
    """
    return "us-east-1"


@pytest.fixture
def test_account_id():
    """
    Test AWS account ID
    """
    return "123456789012"


@pytest.fixture
def test_project_name():
    """
    Test project name
    """
    return "test-serverless-platform"
