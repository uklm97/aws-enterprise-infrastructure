"""
Fleet Management Module
Handles monitoring and management of IoT device fleets
"""

import logging
from typing import Dict, List, Any, Optional
import boto3
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class FleetManager:
    """Manages IoT device fleets."""

    def __init__(self, region_name: str = "us-east-1"):
        """Initialize fleet manager."""
        self.region_name = region_name
        self.iot_client = boto3.client("iot", region_name=region_name)
        self.cloudwatch_client = boto3.client("cloudwatch", region_name=region_name)
        logger.info(f"Initialized FleetManager for region: {region_name}")

    def get_fleet_status(self) -> Dict[str, Any]:
        """Get overall fleet status."""
        try:
            things = []
            paginator = self.iot_client.get_paginator("list_things")

            for page in paginator.paginate():
                things.extend(page.get("things", []))

            return {
                "total_devices": len(things),
                "timestamp": datetime.utcnow().isoformat(),
                "devices": things
            }
        except Exception as e:
            logger.error(f"Failed to get fleet status: {e}")
            raise

    def get_device_connectivity_status(self, device_name: str) -> Dict[str, Any]:
        """Get connectivity status of a device."""
        try:
            response = self.iot_client.describe_thing(thingName=device_name)
            return {
                "device_name": device_name,
                "status": "CONNECTED",  # In production, check actual metrics
                "last_seen": datetime.utcnow().isoformat(),
                "attributes": response.get("attributes", {})
            }
        except Exception as e:
            logger.error(f"Failed to get device status for {device_name}: {e}")
            raise

    def publish_fleet_metric(self, metric_name: str, value: float,
                            unit: str = "Count") -> Dict[str, Any]:
        """Publish a custom metric to CloudWatch."""
        try:
            response = self.cloudwatch_client.put_metric_data(
                Namespace="IoT/Fleet",
                MetricData=[
                    {
                        "MetricName": metric_name,
                        "Value": value,
                        "Unit": unit,
                        "Timestamp": datetime.utcnow()
                    }
                ]
            )
            logger.info(f"Published metric: {metric_name} = {value}")
            return response
        except Exception as e:
            logger.error(f"Failed to publish metric: {e}")
            raise

    def get_fleet_metrics(self, metric_name: str,
                         hours: int = 1) -> List[Dict[str, Any]]:
        """Get fleet metrics from CloudWatch."""
        try:
            end_time = datetime.utcnow()
            start_time = end_time - timedelta(hours=hours)

            response = self.cloudwatch_client.get_metric_statistics(
                Namespace="IoT/Fleet",
                MetricName=metric_name,
                StartTime=start_time,
                EndTime=end_time,
                Period=300,  # 5 minutes
                Statistics=["Average", "Sum", "Maximum"]
            )

            return response.get("Datapoints", [])
        except Exception as e:
            logger.error(f"Failed to get fleet metrics: {e}")
            raise

    def bulk_update_devices(self, device_ids: List[str],
                           attributes: Dict[str, str]) -> Dict[str, Any]:
        """Perform bulk update on multiple devices."""
        results = {
            "successful": [],
            "failed": []
        }

        for device_id in device_ids:
            try:
                self.iot_client.update_thing(
                    thingName=device_id,
                    attributePayload={"attributes": attributes}
                )
                results["successful"].append(device_id)
            except Exception as e:
                logger.error(f"Failed to update device {device_id}: {e}")
                results["failed"].append({"device_id": device_id, "error": str(e)})

        return results
