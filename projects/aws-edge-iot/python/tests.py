"""
Unit Tests for AWS Edge IoT Platform
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
import json
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from iot_client import IoTCoreClient
from device_provisioning import DeviceProvisioner
from fleet_manager import FleetManager
from analytics import IoTAnalytics


class TestIoTCoreClient(unittest.TestCase):
    """Tests for IoT Core client."""

    def setUp(self):
        self.client = IoTCoreClient(region_name="us-east-1")

    @patch("boto3.client")
    def test_create_thing(self, mock_boto):
        """Test creating a thing."""
        mock_iot = MagicMock()
        mock_boto.return_value = mock_iot
        mock_iot.create_thing.return_value = {
            "thingArn": "arn:aws:iot:us-east-1:123456789:thing/test-thing"
        }

        result = self.client.create_thing("test-thing")
        self.assertIn("thingArn", result)

    @patch("boto3.client")
    def test_list_things(self, mock_boto):
        """Test listing things."""
        mock_iot = MagicMock()
        mock_boto.return_value = mock_iot
        
        paginator = MagicMock()
        mock_iot.get_paginator.return_value = paginator
        paginator.paginate.return_value = [
            {"things": [{"thingName": "device-1"}]}
        ]

        things = self.client.list_things()
        self.assertEqual(len(things), 1)
        self.assertEqual(things[0]["thingName"], "device-1")

    @patch("boto3.client")
    def test_publish_message(self, mock_boto):
        """Test publishing a message."""
        mock_iot_data = MagicMock()
        mock_boto.return_value = mock_iot_data
        mock_iot_data.publish.return_value = {"messageId": "123"}

        result = self.client.publish_message(
            "test/topic",
            {"temperature": 25.5}
        )
        self.assertEqual(result["messageId"], "123")


class TestDeviceProvisioner(unittest.TestCase):
    """Tests for device provisioning."""

    def setUp(self):
        self.provisioner = DeviceProvisioner(region_name="us-east-1")

    @patch("boto3.client")
    def test_provision_device(self, mock_boto):
        """Test device provisioning."""
        mock_iot = MagicMock()
        mock_boto.return_value = mock_iot

        mock_iot.create_thing.return_value = {
            "thingArn": "arn:aws:iot:us-east-1:123456789:thing/device-1"
        }
        mock_iot.create_keys_and_certificate.return_value = {
            "certificateArn": "arn:aws:iot:us-east-1:123456789:cert/abc",
            "certificatePem": "-----BEGIN CERT-----",
            "keyPair": {"PrivateKey": "-----BEGIN PRIVATE KEY-----"}
        }

        result = self.provisioner.provision_device(
            "device-1",
            "sensor",
            {"location": "warehouse"}
        )

        self.assertEqual(result["device_name"], "device-1")
        self.assertIn("certificate_arn", result)
        self.assertIn("private_key", result)


class TestFleetManager(unittest.TestCase):
    """Tests for fleet management."""

    def setUp(self):
        self.fleet_manager = FleetManager(region_name="us-east-1")

    @patch("boto3.client")
    def test_get_fleet_status(self, mock_boto):
        """Test getting fleet status."""
        mock_iot = MagicMock()
        mock_boto.return_value = mock_iot

        paginator = MagicMock()
        mock_iot.get_paginator.return_value = paginator
        paginator.paginate.return_value = [
            {"things": [
                {"thingName": "device-1"},
                {"thingName": "device-2"}
            ]}
        ]

        status = self.fleet_manager.get_fleet_status()
        self.assertEqual(status["total_devices"], 2)
        self.assertIn("timestamp", status)


class TestIoTAnalytics(unittest.TestCase):
    """Tests for IoT Analytics."""

    def setUp(self):
        self.analytics = IoTAnalytics(region_name="us-east-1")

    @patch("boto3.client")
    def test_create_channel(self, mock_boto):
        """Test creating a channel."""
        mock_analytics = MagicMock()
        mock_boto.return_value = mock_analytics
        mock_analytics.create_channel.return_value = {
            "channelArn": "arn:aws:iotanalytics:us-east-1:123456789:channel/test"
        }

        result = self.analytics.create_channel("test-channel")
        self.assertIn("channelArn", result)


if __name__ == "__main__":
    unittest.main()
