#!/usr/bin/env python3
"""
AWS SageMaker Manager for ML operations.
"""

import boto3
import logging
from typing import List, Dict, Any, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SageMakerManager:
    """AWS SageMaker Manager for ML operations."""
    
    def __init__(self, region: str = 'us-east-1'):
        """Initialize SageMakerManager."""
        self.region = region
        self.sagemaker_client = boto3.client('sagemaker', region_name=region)
    
    def create_notebook_instance(self, instance_name: str,
                                instance_type: str, role_arn: str,
                                volume_size: int = 5) -> bool:
        """Create SageMaker notebook instance."""
        try:
            self.sagemaker_client.create_notebook_instance(
                NotebookInstanceName=instance_name,
                InstanceType=instance_type,
                RoleArn=role_arn,
                VolumeSizeInGB=volume_size
            )
            logger.info(f"Created notebook instance: {instance_name}")
            return True
        except Exception as e:
            if 'already exists' in str(e):
                logger.info(f"Notebook {instance_name} exists")
                return True
            logger.error(f"Error: {str(e)}")
            return False
    
    def start_notebook_instance(self, instance_name: str) -> bool:
        """Start notebook instance."""
        try:
            self.sagemaker_client.start_notebook_instance(
                NotebookInstanceName=instance_name
            )
            logger.info(f"Started notebook: {instance_name}")
            return True
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            return False
    
    def stop_notebook_instance(self, instance_name: str) -> bool:
        """Stop notebook instance."""
        try:
            self.sagemaker_client.stop_notebook_instance(
                NotebookInstanceName=instance_name
            )
            logger.info(f"Stopped notebook: {instance_name}")
            return True
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            return False
    
    def delete_notebook_instance(self, instance_name: str) -> bool:
        """Delete notebook instance."""
        try:
            self.sagemaker_client.delete_notebook_instance(
                NotebookInstanceName=instance_name
            )
            logger.info(f"Deleted notebook: {instance_name}")
            return True
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            return False
    
    def list_notebook_instances(self) -> List[Dict[str, Any]]:
        """List all notebook instances."""
        try:
            response = self.sagemaker_client.list_notebook_instances()
            instances = []
            for inst in response.get('NotebookInstances', []):
                instances.append({
                    'name': inst['NotebookInstanceName'],
                    'status': inst['NotebookInstanceStatus'],
                    'instance_type': inst['InstanceType']
                })
            logger.info(f"Listed {len(instances)} instances")
            return instances
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            return []
    
    def get_notebook_status(self, instance_name: str) -> Optional[str]:
        """Get notebook instance status."""
        try:
            response = self.sagemaker_client.describe_notebook_instance(
                NotebookInstanceName=instance_name
            )
            return response['NotebookInstanceStatus']
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            return None


def main():
    """Main function for testing SageMakerManager."""
    sm = SageMakerManager()
    instances = sm.list_notebook_instances()
    print(f"Notebook instances: {instances}")


if __name__ == "__main__":
    main()
