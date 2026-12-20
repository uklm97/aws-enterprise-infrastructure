"""AWS Client Management Module"""
import boto3, logging
from typing import Dict, List, Optional, Any
from botocore.exceptions import ClientError
from datetime import datetime

class AWSClient:
    def __init__(self, region="us-east-1", logger=None):
        self.region = region
        self.logger = logger or logging.getLogger(__name__)
        self._clients = {}
    
    def _get_client(self, service):
        if service not in self._clients:
            self._clients[service] = boto3.client(service, region_name=self.region)
        return self._clients[service]
    
    def get_instances(self, filters=None):
        try:
            ec2 = self._get_client('ec2')
            response = ec2.describe_instances(**({"Filters": filters} if filters else {}))
            instances = []
            for r in response.get('Reservations', []):
                instances.extend(r.get('Instances', []))
            self.logger.info(f"Retrieved {len(instances)} instances")
            return instances
        except Exception as e:
            self.logger.error(f"Failed to get instances: {e}")
            raise
    
    def start_instances(self, instance_ids):
        if not instance_ids: return False
        try:
            self._get_client('ec2').start_instances(InstanceIds=instance_ids)
            self.logger.info(f"Started instances: {instance_ids}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to start: {e}")
            raise
    
    def stop_instances(self, instance_ids):
        if not instance_ids: return False
        try:
            self._get_client('ec2').stop_instances(InstanceIds=instance_ids)
            self.logger.info(f"Stopped instances: {instance_ids}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to stop: {e}")
            raise
