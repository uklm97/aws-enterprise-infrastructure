#!/usr/bin/env python3
"""
AWS S3 Manager for data lake management.

This module provides S3 bucket management capabilities including bucket creation,
data ingestion, lifecycle policies, and data organization.
"""

import boto3
import logging
import os
from typing import List, Dict, Any, Optional
from botocore.exceptions import ClientError

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class S3Manager:
    """
    AWS S3 Manager for data lake management and operations.
    """
    
    def __init__(self, region: str = 'us-east-1'):
        """Initialize S3Manager with AWS clients."""
        self.region = region
        self.s3_client = boto3.client('s3', region_name=region)
        self.s3_resource = boto3.resource('s3', region_name=region)
    
    def create_data_lake_bucket(self, bucket_name: str, enable_versioning: bool = True,
                               enable_encryption: bool = True) -> bool:
        """
        Create S3 bucket for data lake.
        
        Args:
            bucket_name: Name of the bucket
            enable_versioning: Enable S3 versioning
            enable_encryption: Enable server-side encryption
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Create bucket
            if self.region == 'us-east-1':
                self.s3_client.create_bucket(Bucket=bucket_name)
            else:
                self.s3_client.create_bucket(
                    Bucket=bucket_name,
                    CreateBucketConfiguration={'LocationConstraint': self.region}
                )
            
            logger.info(f"Created S3 bucket: {bucket_name}")
            
            # Block public access
            self.s3_client.put_public_access_block(
                Bucket=bucket_name,
                PublicAccessBlockConfiguration={
                    'BlockPublicAcls': True,
                    'IgnorePublicAcls': True,
                    'BlockPublicPolicy': True,
                    'RestrictPublicBuckets': True
                }
            )
            
            # Enable versioning
            if enable_versioning:
                self.s3_client.put_bucket_versioning(
                    Bucket=bucket_name,
                    VersioningConfiguration={'Status': 'Enabled'}
                )
                logger.info(f"Enabled versioning for bucket: {bucket_name}")
            
            # Enable encryption
            if enable_encryption:
                self.s3_client.put_bucket_encryption(
                    Bucket=bucket_name,
                    ServerSideEncryptionConfiguration={
                        'Rules': [
                            {
                                'ApplyServerSideEncryptionByDefault': {
                                    'SSEAlgorithm': 'AES256'
                                }
                            }
                        ]
                    }
                )
                logger.info(f"Enabled encryption for bucket: {bucket_name}")
            
            return True
            
        except ClientError as e:
            if e.response['Error']['Code'] == 'BucketAlreadyOwnedByYou':
                logger.info(f"Bucket {bucket_name} already exists and is owned by you")
                return True
            elif e.response['Error']['Code'] == 'BucketAlreadyExists':
                logger.error(f"Bucket {bucket_name} already exists but is owned by another account")
                return False
            else:
                logger.error(f"Error creating bucket: {str(e)}")
                return False
        except Exception as e:
            logger.error(f"Unexpected error creating bucket: {str(e)}")
            return False
    
    def create_data_lake_structure(self, bucket_name: str) -> bool:
        """
        Create data lake folder structure (raw, processed, curated, archive).
        """
        try:
            zones = ['raw', 'processed', 'curated', 'archive']
            
            for zone in zones:
                for path in ['', '/data', '/metadata', '/logs']:
                    key = f"{zone}/{path.lstrip('/')}" if path else zone
                    self.s3_client.put_object(
                        Bucket=bucket_name,
                        Key=f"{key}/.gitkeep"
                    )
                    logger.info(f"Created folder structure: {key}")
            
            return True
        except Exception as e:
            logger.error(f"Error creating data lake structure: {str(e)}")
            return False
    
    def set_lifecycle_policy(self, bucket_name: str) -> bool:
        """Set S3 lifecycle policy for cost optimization."""
        try:
            lifecycle_policy = {
                'Rules': [
                    {
                        'ID': 'Archive old data',
                        'Status': 'Enabled',
                        'Filter': {'Prefix': ''},
                        'Transitions': [
                            {'Days': 30, 'StorageClass': 'STANDARD_IA'},
                            {'Days': 90, 'StorageClass': 'GLACIER'},
                            {'Days': 365, 'StorageClass': 'DEEP_ARCHIVE'}
                        ]
                    }
                ]
            }
            
            self.s3_client.put_bucket_lifecycle_configuration(
                Bucket=bucket_name,
                LifecycleConfiguration=lifecycle_policy
            )
            
            logger.info(f"Set lifecycle policy for bucket: {bucket_name}")
            return True
        except Exception as e:
            logger.error(f"Error setting lifecycle policy: {str(e)}")
            return False
    
    def upload_file(self, file_path: str, bucket_name: str, s3_key: str) -> bool:
        """Upload file to S3."""
        try:
            self.s3_client.upload_file(file_path, bucket_name, s3_key)
            logger.info(f"Uploaded file: {file_path} to s3://{bucket_name}/{s3_key}")
            return True
        except Exception as e:
            logger.error(f"Error uploading file: {str(e)}")
            return False
    
    def download_file(self, bucket_name: str, s3_key: str, file_path: str) -> bool:
        """Download file from S3."""
        try:
            self.s3_client.download_file(bucket_name, s3_key, file_path)
            logger.info(f"Downloaded file: s3://{bucket_name}/{s3_key} to {file_path}")
            return True
        except Exception as e:
            logger.error(f"Error downloading file: {str(e)}")
            return False
    
    def list_objects(self, bucket_name: str, prefix: str = '') -> List[Dict[str, Any]]:
        """List objects in S3 bucket."""
        try:
            objects = []
            paginator = self.s3_client.get_paginator('list_objects_v2')
            pages = paginator.paginate(Bucket=bucket_name, Prefix=prefix)
            
            for page in pages:
                if 'Contents' in page:
                    for obj in page['Contents']:
                        objects.append({
                            'key': obj['Key'],
                            'size': obj['Size'],
                            'last_modified': obj['LastModified'],
                            'storage_class': obj['StorageClass']
                        })
            
            logger.info(f"Listed {len(objects)} objects in {bucket_name}")
            return objects
        except Exception as e:
            logger.error(f"Error listing objects: {str(e)}")
            return []
    
    def delete_object(self, bucket_name: str, s3_key: str) -> bool:
        """Delete object from S3."""
        try:
            self.s3_client.delete_object(Bucket=bucket_name, Key=s3_key)
            logger.info(f"Deleted object: s3://{bucket_name}/{s3_key}")
            return True
        except Exception as e:
            logger.error(f"Error deleting object: {str(e)}")
            return False
    
    def get_bucket_size(self, bucket_name: str) -> int:
        """Get total size of S3 bucket in bytes."""
        try:
            total_size = 0
            paginator = self.s3_client.get_paginator('list_objects_v2')
            pages = paginator.paginate(Bucket=bucket_name)
            
            for page in pages:
                if 'Contents' in page:
                    for obj in page['Contents']:
                        total_size += obj['Size']
            
            logger.info(f"Bucket {bucket_name} size: {total_size} bytes")
            return total_size
        except Exception as e:
            logger.error(f"Error getting bucket size: {str(e)}")
            return 0


def main():
    """Main function for testing S3Manager."""
    s3_manager = S3Manager()
    
    bucket_name = "my-data-lake-bucket"
    if s3_manager.create_data_lake_bucket(bucket_name):
        s3_manager.create_data_lake_structure(bucket_name)
        s3_manager.set_lifecycle_policy(bucket_name)
        objects = s3_manager.list_objects(bucket_name)
        print(f"Objects in bucket: {objects}")


if __name__ == "__main__":
    main()
