"""AWS Service Manager - Central AWS service integration"""

import logging
import json
from typing import Dict, Any, Optional
from datetime import datetime
import boto3
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)


class AWSServiceManager:
    """Manages AWS service interactions and authentication"""
    
    def __init__(self, region: str = "us-east-1", profile: Optional[str] = None):
        """Initialize AWS Service Manager"""
        self.region = region
        self.profile = profile
        self._clients = {}
        self._resources = {}
        logger.info(f"AWS Service Manager initialized for region: {region}")
        
    def get_account_id(self) -> str:
        """Get AWS account ID"""
        try:
            sts = self._get_client("sts")
            account_id = sts.get_caller_identity()["Account"]
            logger.info(f"Retrieved AWS Account ID: {account_id}")
            return account_id
        except ClientError as e:
            logger.error(f"Failed to get AWS account ID: {str(e)}")
            raise
    
    def get_region(self) -> str:
        """Get configured AWS region"""
        return self.region
    
    def _get_client(self, service_name: str):
        """Get or create AWS service client with caching"""
        cache_key = f"{service_name}_{self.region}_{self.profile}"
        
        if cache_key not in self._clients:
            try:
                session = boto3.Session(profile_name=self.profile, region_name=self.region)
                self._clients[cache_key] = session.client(service_name)
                logger.debug(f"Created client for service: {service_name}")
            except Exception as e:
                logger.error(f"Failed to create client for {service_name}: {str(e)}")
                raise
        
        return self._clients[cache_key]
    
    def _get_resource(self, service_name: str):
        """Get or create AWS service resource with caching"""
        cache_key = f"{service_name}_{self.region}_{self.profile}"
        
        if cache_key not in self._resources:
            try:
                session = boto3.Session(profile_name=self.profile, region_name=self.region)
                self._resources[cache_key] = session.resource(service_name)
                logger.debug(f"Created resource for service: {service_name}")
            except Exception as e:
                logger.error(f"Failed to create resource for {service_name}: {str(e)}")
                raise
        
        return self._resources[cache_key]
    
    def get_bedrock_client(self):
        """Get Bedrock client"""
        return self._get_client("bedrock")
    
    def get_bedrock_runtime_client(self):
        """Get Bedrock Runtime client"""
        return self._get_client("bedrock-runtime")
    
    def get_s3_client(self):
        """Get S3 client"""
        return self._get_client("s3")
    
    def get_s3_resource(self):
        """Get S3 resource"""
        return self._get_resource("s3")
    
    def get_cloudwatch_client(self):
        """Get CloudWatch client"""
        return self._get_client("cloudwatch")
    
    def health_check(self) -> Dict[str, Any]:
        """Perform health check on AWS services"""
        results = {
            "timestamp": datetime.utcnow().isoformat(),
            "account_id": None,
            "region": self.region,
            "services": {}
        }
        
        try:
            results["account_id"] = self.get_account_id()
            results["services"]["sts"] = "healthy"
        except Exception as e:
            results["services"]["sts"] = f"unhealthy: {str(e)}"
        
        for service in ["s3", "bedrock", "cloudwatch"]:
            try:
                self._get_client(service)
                results["services"][service] = "healthy"
            except Exception as e:
                results["services"][service] = f"unhealthy: {str(e)}"
        
        logger.info(f"Health check results: {json.dumps(results)}")
        return results
