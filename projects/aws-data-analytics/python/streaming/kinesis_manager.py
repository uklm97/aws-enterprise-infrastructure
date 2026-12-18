#!/usr/bin/env python3
"""
AWS Kinesis Manager for real-time data streaming.
"""

import boto3
import json
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class KinesisManager:
    """AWS Kinesis Manager for real-time data streaming."""
    
    def __init__(self, region: str = 'us-east-1'):
        """Initialize KinesisManager."""
        self.region = region
        self.kinesis_client = boto3.client('kinesis', region_name=region)
        self.firehose_client = boto3.client('firehose', region_name=region)
    
    def create_stream(self, stream_name: str, shard_count: int = 1) -> bool:
        """Create Kinesis Data Stream."""
        try:
            self.kinesis_client.create_stream(
                StreamName=stream_name,
                ShardCount=shard_count
            )
            logger.info(f"Created Kinesis stream: {stream_name}")
            return True
        except self.kinesis_client.exceptions.ResourceInUseException:
            logger.info(f"Stream {stream_name} already exists")
            return True
        except Exception as e:
            logger.error(f"Error creating stream: {str(e)}")
            return False
    
    def put_record(self, stream_name: str, data: Dict[str, Any],
                  partition_key: str = None) -> Optional[str]:
        """Put record into Kinesis stream."""
        try:
            if partition_key is None:
                partition_key = str(datetime.now().timestamp())
            
            response = self.kinesis_client.put_record(
                StreamName=stream_name,
                Data=json.dumps(data),
                PartitionKey=partition_key
            )
            logger.info(f"Put record to stream {stream_name}")
            return response['ShardId']
        except Exception as e:
            logger.error(f"Error putting record: {str(e)}")
            return None
    
    def put_records(self, stream_name: str, records: List[Dict[str, Any]]) -> int:
        """Put multiple records into Kinesis stream."""
        try:
            kinesis_records = [
                {
                    'Data': json.dumps(r),
                    'PartitionKey': str(datetime.now().timestamp())
                }
                for r in records
            ]
            
            response = self.kinesis_client.put_records(
                StreamName=stream_name,
                Records=kinesis_records
            )
            
            success_count = len(records) - response['FailedRecordCount']
            logger.info(f"Put {success_count}/{len(records)} records")
            return success_count
        except Exception as e:
            logger.error(f"Error putting records: {str(e)}")
            return 0
    
    def list_streams(self) -> List[str]:
        """List all Kinesis streams."""
        try:
            response = self.kinesis_client.list_streams()
            streams = response.get('StreamNames', [])
            logger.info(f"Listed {len(streams)} streams")
            return streams
        except Exception as e:
            logger.error(f"Error listing streams: {str(e)}")
            return []
    
    def describe_stream(self, stream_name: str) -> Dict[str, Any]:
        """Get stream details."""
        try:
            response = self.kinesis_client.describe_stream(StreamName=stream_name)
            return response['StreamDescription']
        except Exception as e:
            logger.error(f"Error describing stream: {str(e)}")
            return {}
    
    def delete_stream(self, stream_name: str) -> bool:
        """Delete Kinesis stream."""
        try:
            self.kinesis_client.delete_stream(StreamName=stream_name)
            logger.info(f"Deleted stream: {stream_name}")
            return True
        except Exception as e:
            logger.error(f"Error deleting stream: {str(e)}")
            return False


def main():
    """Main function for testing KinesisManager."""
    km = KinesisManager()
    
    stream_name = "my-data-stream"
    if km.create_stream(stream_name, shard_count=1):
        data = {"timestamp": datetime.now().isoformat(), "value": 100}
        km.put_record(stream_name, data)
        streams = km.list_streams()
        print(f"Streams: {streams}")


if __name__ == "__main__":
    main()
