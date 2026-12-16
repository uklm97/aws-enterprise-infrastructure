"""
AWS Serverless Platform
Complete production-ready serverless infrastructure on AWS
"""

__version__ = "1.0.0"
__author__ = "Development Team"
__description__ = "AWS Serverless Platform - Lambda, DynamoDB, SQS, SNS, Step Functions, API Gateway"

from . import lambda_manager
from . import dynamodb_manager
from . import sqs_sns_manager
from . import step_functions_manager
from . import api_gateway_manager

__all__ = [
    'lambda_manager',
    'dynamodb_manager',
    'sqs_sns_manager',
    'step_functions_manager',
    'api_gateway_manager'
]
