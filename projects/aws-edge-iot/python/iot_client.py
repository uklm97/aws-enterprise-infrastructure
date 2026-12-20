"""
AWS IoT Core Client Module
Provides device provisioning and management capabilities
"""

import json
import logging
from typing import Dict, List, Any, Optional
import boto3
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)


class IoTCoreClient:
    """Client for AWS IoT Core operations."""

    def __init__(self, region_name: str = "us-east-1"):
        """Initialize IoT Core client."""
        self.region_name = region_name
        self.iot_client = boto3.client("iot", region_name=region_name)
        self.iot_data_client = boto3.client("iot-data", region_name=region_name)
        logger.info(f"Initialized IoT Core client for region: {region_name}")

    def create_thing(self, thing_name: str, thing_type_name: Optional[str] = None,
                     attributes: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
        """Create an IoT thing."""
        try:
            params = {"thingName": thing_name}
            if thing_type_name:
                params["thingTypeName"] = thing_type_name
            if attributes:
                params["attributePayload"] = {"attributes": attributes}

            response = self.iot_client.create_thing(**params)
            logger.info(f"Created thing: {thing_name}")
            return response
        except ClientError as e:
            logger.error(f"Failed to create thing {thing_name}: {e}")
            raise

    def delete_thing(self, thing_name: str) -> Dict[str, Any]:
        """Delete an IoT thing."""
        try:
            response = self.iot_client.delete_thing(thingName=thing_name)
            logger.info(f"Deleted thing: {thing_name}")
            return response
        except ClientError as e:
            logger.error(f"Failed to delete thing {thing_name}: {e}")
            raise

    def describe_thing(self, thing_name: str) -> Dict[str, Any]:
        """Describe an IoT thing."""
        try:
            response = self.iot_client.describe_thing(thingName=thing_name)
            return response
        except ClientError as e:
            logger.error(f"Failed to describe thing {thing_name}: {e}")
            raise

    def list_things(self, thing_type_name: Optional[str] = None) -> List[Dict[str, Any]]:
        """List all IoT things."""
        try:
            things = []
            paginator = self.iot_client.get_paginator("list_things")
            page_iterator = paginator.paginate(
                thingTypeName=thing_type_name
            ) if thing_type_name else paginator.paginate()

            for page in page_iterator:
                things.extend(page.get("things", []))

            logger.info(f"Retrieved {len(things)} things")
            return things
        except ClientError as e:
            logger.error(f"Failed to list things: {e}")
            raise

    def publish_message(self, topic: str, payload: Dict[str, Any],
                       qos: int = 1) -> Dict[str, Any]:
        """Publish a message to an IoT topic."""
        try:
            response = self.iot_data_client.publish(
                topic=topic,
                qos=qos,
                payload=json.dumps(payload)
            )
            logger.debug(f"Published message to topic: {topic}")
            return response
        except ClientError as e:
            logger.error(f"Failed to publish message to {topic}: {e}")
            raise

    def create_certificate(self, set_as_active: bool = True) -> Dict[str, Any]:
        """Create a certificate for device authentication."""
        try:
            response = self.iot_client.create_keys_and_certificate(
                setAsActive=set_as_active
            )
            logger.info(f"Created certificate: {response['certificateId']}")
            return response
        except ClientError as e:
            logger.error(f"Failed to create certificate: {e}")
            raise
