"""S3 Manager for document storage and retrieval"""

import logging
import io
from typing import List, Optional, Dict, Any
from datetime import datetime
from botocore.exceptions import ClientError
from .aws_manager import AWSServiceManager

logger = logging.getLogger(__name__)


class S3Manager:
    """Manages S3 operations for RAG platform"""
    
    def __init__(self, aws_manager: AWSServiceManager):
        """Initialize S3 Manager"""
        self.aws_manager = aws_manager
        self.s3_client = aws_manager.get_s3_client()
        self.s3_resource = aws_manager.get_s3_resource()
        logger.info("S3 Manager initialized")
    
    def upload_document(self, bucket: str, key: str, file_content: bytes,
                       metadata: Optional[Dict[str, str]] = None) -> bool:
        """Upload document to S3"""
        try:
            kwargs = {"Body": file_content}
            if metadata:
                kwargs["Metadata"] = metadata
            
            self.s3_client.put_object(Bucket=bucket, Key=key, **kwargs)
            logger.info(f"Uploaded document to s3://{bucket}/{key}")
            return True
        except ClientError as e:
            logger.error(f"Failed to upload document: {str(e)}")
            return False
    
    def download_document(self, bucket: str, key: str) -> Optional[bytes]:
        """Download document from S3"""
        try:
            response = self.s3_client.get_object(Bucket=bucket, Key=key)
            content = response["Body"].read()
            logger.info(f"Downloaded document from s3://{bucket}/{key}")
            return content
        except ClientError as e:
            logger.error(f"Failed to download document: {str(e)}")
            return None
    
    def list_documents(self, bucket: str, prefix: str = "") -> List[Dict[str, Any]]:
        """List documents in S3 bucket"""
        try:
            response = self.s3_client.list_objects_v2(
                Bucket=bucket,
                Prefix=prefix,
                MaxKeys=1000
            )
            
            documents = []
            if "Contents" in response:
                for obj in response["Contents"]:
                    documents.append({
                        "key": obj["Key"],
                        "size": obj["Size"],
                        "last_modified": obj["LastModified"].isoformat(),
                    })
            
            logger.info(f"Listed {len(documents)} documents in {bucket}")
            return documents
        except ClientError as e:
            logger.error(f"Failed to list documents: {str(e)}")
            return []
    
    def delete_document(self, bucket: str, key: str) -> bool:
        """Delete document from S3"""
        try:
            self.s3_client.delete_object(Bucket=bucket, Key=key)
            logger.info(f"Deleted document from s3://{bucket}/{key}")
            return True
        except ClientError as e:
            logger.error(f"Failed to delete document: {str(e)}")
            return False
    
    def create_bucket(self, bucket_name: str, region: Optional[str] = None) -> bool:
        """Create S3 bucket"""
        try:
            region = region or self.aws_manager.get_region()
            
            if region == "us-east-1":
                self.s3_client.create_bucket(Bucket=bucket_name)
            else:
                self.s3_client.create_bucket(
                    Bucket=bucket_name,
                    CreateBucketConfiguration={"LocationConstraint": region}
                )
            
            logger.info(f"Created S3 bucket: {bucket_name}")
            return True
        except ClientError as e:
            logger.error(f"Failed to create bucket: {str(e)}")
            return False
