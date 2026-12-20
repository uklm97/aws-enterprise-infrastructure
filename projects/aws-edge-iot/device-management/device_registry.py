"""
Device Registry Module
Manages device registration and lifecycle
"""

import json
import logging
import csv
from typing import List, Dict, Any, Optional
from datetime import datetime
import boto3

logger = logging.getLogger(__name__)


class DeviceRegistry:
    """Manages IoT device registry and metadata."""

    def __init__(self, region_name: str = "us-east-1"):
        """Initialize device registry."""
        self.region_name = region_name
        self.iot_client = boto3.client("iot", region_name=region_name)
        self.dynamodb = boto3.resource("dynamodb", region_name=region_name)
        logger.info("Initialized DeviceRegistry")

    def register_device(self, device_id: str, device_name: str,
                       device_type: str, metadata: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Register a new device in the registry.

        Args:
            device_id: Unique device identifier
            device_name: Friendly device name
            device_type: Type of device
            metadata: Additional metadata

        Returns:
            Device registration details
        """
        try:
            # Create thing in AWS IoT
            thing_response = self.iot_client.create_thing(
                thingName=device_id,
                attributePayload={
                    "attributes": {
                        "deviceName": device_name,
                        "deviceType": device_type,
                        "registeredAt": datetime.utcnow().isoformat(),
                        **(metadata or {})
                    }
                }
            )

            logger.info(f"Registered device: {device_id}")
            return {
                "device_id": device_id,
                "device_name": device_name,
                "device_type": device_type,
                "thing_arn": thing_response["thingArn"],
                "registered_at": datetime.utcnow().isoformat()
            }

        except Exception as e:
            logger.error(f"Failed to register device {device_id}: {e}")
            raise

    def bulk_register_devices(self, devices: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Register multiple devices from a list.

        Args:
            devices: List of device dictionaries

        Returns:
            Registration results
        """
        results = {
            "successful": [],
            "failed": []
        }

        for device in devices:
            try:
                result = self.register_device(
                    device_id=device["device_id"],
                    device_name=device.get("device_name", ""),
                    device_type=device.get("device_type", ""),
                    metadata=device.get("metadata")
                )
                results["successful"].append(result)
            except Exception as e:
                results["failed"].append({
                    "device_id": device.get("device_id"),
                    "error": str(e)
                })

        logger.info(f"Bulk registration complete: {len(results['successful'])} "
                   f"successful, {len(results['failed'])} failed")
        return results

    def import_devices_from_csv(self, csv_file_path: str) -> Dict[str, Any]:
        """Import devices from CSV file."""
        try:
            devices = []
            with open(csv_file_path, "r") as f:
                reader = csv.DictReader(f)
                devices = list(reader)

            return self.bulk_register_devices(devices)
        except Exception as e:
            logger.error(f"Failed to import devices from CSV: {e}")
            raise

    def deregister_device(self, device_id: str) -> Dict[str, Any]:
        """Deregister a device."""
        try:
            response = self.iot_client.delete_thing(thingName=device_id)
            logger.info(f"Deregistered device: {device_id}")
            return response
        except Exception as e:
            logger.error(f"Failed to deregister device {device_id}: {e}")
            raise

    def list_all_devices(self) -> List[Dict[str, Any]]:
        """List all registered devices."""
        try:
            devices = []
            paginator = self.iot_client.get_paginator("list_things")

            for page in paginator.paginate():
                devices.extend(page.get("things", []))

            logger.info(f"Retrieved {len(devices)} devices")
            return devices
        except Exception as e:
            logger.error(f"Failed to list devices: {e}")
            raise

    def get_device_info(self, device_id: str) -> Dict[str, Any]:
        """Get detailed information about a device."""
        try:
            response = self.iot_client.describe_thing(thingName=device_id)
            return response
        except Exception as e:
            logger.error(f"Failed to get device info for {device_id}: {e}")
            raise

    def export_devices_to_csv(self, output_file: str) -> str:
        """Export all devices to CSV file."""
        try:
            devices = self.list_all_devices()

            with open(output_file, "w", newline="") as f:
                if not devices:
                    logger.warning("No devices to export")
                    return output_file

                fieldnames = ["thingName", "thingArn", "thingTypeName", "version"]
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(devices)

            logger.info(f"Exported {len(devices)} devices to {output_file}")
            return output_file
        except Exception as e:
            logger.error(f"Failed to export devices to CSV: {e}")
            raise
