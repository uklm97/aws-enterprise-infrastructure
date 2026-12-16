"""
AWS utilities for Cost Governance Platform
"""

import boto3
from typing import Optional, Dict, Any, List
from botocore.exceptions import ClientError
from logging import Logger
from ..logger import setup_logger
from ..config import Config
from ..exceptions import AWSAPIError, InsufficientPermissionsError


class AWSClient:
    """AWS client wrapper with error handling"""
    
    def __init__(self, region: str = None, logger: Logger = None):
        """Initialize AWS Client"""
        self.region = region or Config.AWS_REGION
        self.logger = logger or setup_logger(__name__)
        
        # Initialize AWS clients
        self.ce_client = boto3.client("ce", region_name=self.region)
        self.budgets_client = boto3.client("budgets", region_name=self.region)
        self.cloudwatch_client = boto3.client("cloudwatch", region_name=self.region)
        self.sns_client = boto3.client("sns", region_name=self.region)
        self.ec2_client = boto3.client("ec2", region_name=self.region)
        self.sts_client = boto3.client("sts", region_name=self.region)
    
    def get_account_id(self) -> str:
        """Get current AWS account ID"""
        try:
            response = self.sts_client.get_caller_identity()
            return response["Account"]
        except ClientError as e:
            self.logger.error(f"Failed to get account ID: {str(e)}")
            raise AWSAPIError(f"Failed to get account ID: {str(e)}")
    
    def check_permissions(self) -> bool:
        """Check if IAM user has required permissions"""
        try:
            self.sts_client.get_caller_identity()
            self.logger.info("IAM permissions check passed")
            return True
        except ClientError as e:
            if e.response["Error"]["Code"] == "AccessDenied":
                raise InsufficientPermissionsError("Insufficient IAM permissions")
            raise AWSAPIError(f"Permission check failed: {str(e)}")
    
    def put_metric_data(self, namespace: str, metric_data: List[Dict]) -> bool:
        """Put custom metric data to CloudWatch"""
        try:
            self.cloudwatch_client.put_metric_data(
                Namespace=namespace,
                MetricData=metric_data
            )
            self.logger.info(f"Metric data written to {namespace}")
            return True
        except ClientError as e:
            self.logger.error(f"Failed to put metric data: {str(e)}")
            raise AWSAPIError(f"Failed to put metric data: {str(e)}")
    
    def publish_to_sns(self, topic_arn: str, message: str, subject: str = None) -> str:
        """Publish message to SNS topic"""
        try:
            kwargs = {"TopicArn": topic_arn, "Message": message}
            if subject:
                kwargs["Subject"] = subject
            
            response = self.sns_client.publish(**kwargs)
            self.logger.info(f"Message published to SNS topic")
            return response["MessageId"]
        except ClientError as e:
            self.logger.error(f"Failed to publish to SNS: {str(e)}")
            raise AWSAPIError(f"Failed to publish to SNS: {str(e)}")
    
    def get_cost_and_usage(self, **kwargs) -> Dict[str, Any]:
        """Get cost and usage data"""
        try:
            response = self.ce_client.get_cost_and_usage(**kwargs)
            self.logger.info("Cost and usage data retrieved")
            return response
        except ClientError as e:
            self.logger.error(f"Failed to get cost and usage: {str(e)}")
            raise AWSAPIError(f"Failed to get cost and usage: {str(e)}")
