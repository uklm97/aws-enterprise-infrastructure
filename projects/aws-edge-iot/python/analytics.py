"""
Analytics Module
Handles IoT data analytics and processing
"""

import logging
from typing import Dict, List, Any
import boto3
from datetime import datetime

logger = logging.getLogger(__name__)


class IoTAnalytics:
    """Provides IoT data analytics capabilities."""

    def __init__(self, region_name: str = "us-east-1"):
        """Initialize IoT Analytics client."""
        self.region_name = region_name
        self.iotanalytics_client = boto3.client(
            "iotanalytics", region_name=region_name
        )
        self.kinesis_client = boto3.client("kinesis", region_name=region_name)
        logger.info(f"Initialized IoTAnalytics for region: {region_name}")

    def create_channel(self, channel_name: str) -> Dict[str, Any]:
        """Create an IoT Analytics channel."""
        try:
            response = self.iotanalytics_client.create_channel(
                channelName=channel_name
            )
            logger.info(f"Created channel: {channel_name}")
            return response
        except Exception as e:
            logger.error(f"Failed to create channel {channel_name}: {e}")
            raise

    def create_datastore(self, datastore_name: str) -> Dict[str, Any]:
        """Create an IoT Analytics datastore."""
        try:
            response = self.iotanalytics_client.create_datastore(
                datastoreName=datastore_name
            )
            logger.info(f"Created datastore: {datastore_name}")
            return response
        except Exception as e:
            logger.error(f"Failed to create datastore {datastore_name}: {e}")
            raise

    def create_pipeline(self, pipeline_name: str, channel_name: str,
                       datastore_name: str) -> Dict[str, Any]:
        """Create an IoT Analytics pipeline."""
        try:
            response = self.iotanalytics_client.create_pipeline(
                pipelineName=pipeline_name,
                pipelineActivities=[
                    {
                        "channel": {
                            "name": "channelActivity",
                            "channelName": channel_name,
                            "next": "datastoreActivity"
                        }
                    },
                    {
                        "datastore": {
                            "name": "datastoreActivity",
                            "datastoreName": datastore_name
                        }
                    }
                ]
            )
            logger.info(f"Created pipeline: {pipeline_name}")
            return response
        except Exception as e:
            logger.error(f"Failed to create pipeline {pipeline_name}: {e}")
            raise

    def publish_to_kinesis(self, stream_name: str, data: Dict[str, Any],
                          partition_key: str) -> Dict[str, Any]:
        """Publish data to Kinesis stream."""
        try:
            response = self.kinesis_client.put_record(
                StreamName=stream_name,
                Data=str(data).encode("utf-8"),
                PartitionKey=partition_key
            )
            logger.debug(f"Published to Kinesis stream: {stream_name}")
            return response
        except Exception as e:
            logger.error(f"Failed to publish to Kinesis: {e}")
            raise

    def create_dataset(self, dataset_name: str, actions: List[Dict]) -> Dict[str, Any]:
        """Create an IoT Analytics dataset."""
        try:
            response = self.iotanalytics_client.create_dataset(
                datasetName=dataset_name,
                actions=actions
            )
            logger.info(f"Created dataset: {dataset_name}")
            return response
        except Exception as e:
            logger.error(f"Failed to create dataset {dataset_name}: {e}")
            raise

    def run_pipeline_activity(self, pipeline_name: str) -> Dict[str, Any]:
        """Trigger a pipeline activity run."""
        try:
            response = self.iotanalytics_client.run_pipeline_activity(
                pipelineActivity={},
                payloads=[]
            )
            logger.info(f"Ran pipeline activity for: {pipeline_name}")
            return response
        except Exception as e:
            logger.error(f"Failed to run pipeline activity: {e}")
            raise
