"""
Over-The-Air (OTA) Updates Module
Manages device firmware and configuration updates
"""

import json
import logging
from typing import Dict, Any, Optional
from datetime import datetime
import boto3

logger = logging.getLogger(__name__)


class OTAUpdateManager:
    """Manages OTA updates for IoT devices."""

    def __init__(self, region_name: str = "us-east-1"):
        """Initialize OTA update manager."""
        self.region_name = region_name
        self.iot_client = boto3.client("iot", region_name=region_name)
        self.s3_client = boto3.client("s3", region_name=region_name)
        logger.info("Initialized OTAUpdateManager")

    def create_ota_update(self, update_id: str, targets: list,
                         target_selection: str = "CONTINUOUS",
                         file_location: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Create an OTA update job.

        Args:
            update_id: Unique update identifier
            targets: List of device IDs or thing group ARNs
            target_selection: CONTINUOUS or SNAPSHOT
            file_location: S3 file location details

        Returns:
            OTA update details
        """
        try:
            params = {
                "otaUpdateId": update_id,
                "targets": targets,
                "targetSelection": target_selection,
            }

            if file_location:
                params["files"] = file_location

            response = self.iot_client.create_ota_update(**params)
            logger.info(f"Created OTA update: {update_id}")
            return response
        except Exception as e:
            logger.error(f"Failed to create OTA update {update_id}: {e}")
            raise

    def get_ota_update(self, update_id: str) -> Dict[str, Any]:
        """Get OTA update details."""
        try:
            response = self.iot_client.get_ota_update(otaUpdateId=update_id)
            return response
        except Exception as e:
            logger.error(f"Failed to get OTA update {update_id}: {e}")
            raise

    def cancel_ota_update(self, update_id: str) -> Dict[str, Any]:
        """Cancel an OTA update."""
        try:
            response = self.iot_client.cancel_ota_update(otaUpdateId=update_id)
            logger.info(f"Cancelled OTA update: {update_id}")
            return response
        except Exception as e:
            logger.error(f"Failed to cancel OTA update {update_id}: {e}")
            raise

    def list_ota_updates(self) -> list:
        """List all OTA updates."""
        try:
            updates = []
            paginator = self.iot_client.get_paginator("list_ota_updates")

            for page in paginator.paginate():
                updates.extend(page.get("otaUpdates", []))

            logger.info(f"Retrieved {len(updates)} OTA updates")
            return updates
        except Exception as e:
            logger.error(f"Failed to list OTA updates: {e}")
            raise

    def upload_firmware_to_s3(self, bucket: str, key: str,
                             file_path: str) -> Dict[str, Any]:
        """Upload firmware file to S3."""
        try:
            response = self.s3_client.upload_file(
                file_path,
                bucket,
                key
            )
            logger.info(f"Uploaded firmware to s3://{bucket}/{key}")
            return response
        except Exception as e:
            logger.error(f"Failed to upload firmware to S3: {e}")
            raise

    def describe_ota_update(self, update_id: str) -> Dict[str, Any]:
        """Get detailed OTA update information."""
        try:
            response = self.iot_client.describe_ota_update(
                otaUpdateId=update_id
            )
            return response
        except Exception as e:
            logger.error(f"Failed to describe OTA update: {e}")
            raise

    def delete_ota_update(self, update_id: str) -> Dict[str, Any]:
        """Delete an OTA update."""
        try:
            response = self.iot_client.delete_ota_update(
                otaUpdateId=update_id
            )
            logger.info(f"Deleted OTA update: {update_id}")
            return response
        except Exception as e:
            logger.error(f"Failed to delete OTA update: {e}")
            raise
