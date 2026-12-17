#!/usr/bin/env python3
"""AWS SageMaker Manager"""
import boto3
import json
from datetime import datetime
from typing import Dict, List, Optional, Any
from botocore.exceptions import ClientError
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SageMakerManager:
    """AWS SageMaker management"""
    
    def __init__(self, region: str = 'us-east-1'):
        self.region = region
        self.sagemaker_client = boto3.client('sagemaker', region_name=region)
        self.sts_client = boto3.client('sts', region_name=region)
    
    def list_training_jobs(self, max_results: int = 10) -> List[Dict]:
        """List SageMaker training jobs"""
        try:
            response = self.sagemaker_client.list_training_jobs(
                MaxResults=min(max_results, 100),
                SortOrder='Descending'
            )
            return response.get('TrainingJobSummaries', [])
        except ClientError as e:
            logger.error(f"Error: {e}")
            return []
    
    def list_models(self) -> List[Dict]:
        """List SageMaker models"""
        try:
            response = self.sagemaker_client.list_models()
            return response.get('Models', [])
        except ClientError as e:
            logger.error(f"Error: {e}")
            return []
    
    def list_endpoints(self) -> List[Dict]:
        """List SageMaker endpoints"""
        try:
            response = self.sagemaker_client.list_endpoints()
            return response.get('Endpoints', [])
        except ClientError as e:
            logger.error(f"Error: {e}")
            return []
    
    def get_account_id(self) -> Optional[str]:
        """Get AWS account ID"""
        try:
            response = self.sts_client.get_caller_identity()
            return response['Account']
        except ClientError as e:
            logger.error(f"Error: {e}")
            return None


if __name__ == "__main__":
    mgr = SageMakerManager()
    print(f"Account: {mgr.get_account_id()}")
