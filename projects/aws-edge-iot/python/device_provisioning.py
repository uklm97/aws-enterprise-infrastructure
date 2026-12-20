"""
Device Provisioning Module
Handles device provisioning, certificate generation, and registration
"""

import json
import logging
from typing import Dict, Any, Optional
import boto3
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)


class DeviceProvisioner:
    """Handles device provisioning and onboarding."""

    def __init__(self, region_name: str = "us-east-1"):
        """Initialize device provisioner."""
        self.region_name = region_name
        self.iot_client = boto3.client("iot", region_name=region_name)
        logger.info(f"Initialized DeviceProvisioner for region: {region_name}")

    def provision_device(self, device_name: str, device_type: str,
                        attributes: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
        """
        Provision a new device.

        Args:
            device_name: Unique device identifier
            device_type: Type of device
            attributes: Device attributes

        Returns:
            Device provisioning details
        """
        try:
            # Create thing
            thing_params = {
                "thingName": device_name,
                "attributePayload": {
                    "attributes": {
                        "deviceType": device_type,
                        **(attributes or {})
                    }
                }
            }

            thing_response = self.iot_client.create_thing(**thing_params)
            logger.info(f"Provisioned device thing: {device_name}")

            # Create certificate
            cert_response = self.iot_client.create_keys_and_certificate(
                setAsActive=True
            )

            certificate_arn = cert_response["certificateArn"]
            certificate_pem = cert_response["certificatePem"]
            private_key = cert_response["keyPair"]["PrivateKey"]

            logger.info(f"Created certificate for device: {device_name}")

            return {
                "device_name": device_name,
                "thing_arn": thing_response["thingArn"],
                "certificate_arn": certificate_arn,
                "certificate_pem": certificate_pem,
                "private_key": private_key,
                "device_type": device_type
            }

        except ClientError as e:
            logger.error(f"Failed to provision device {device_name}: {e}")
            raise

    def attach_policy_to_certificate(self, cert_arn: str,
                                     policy_name: str) -> Dict[str, Any]:
        """Attach a policy to a certificate."""
        try:
            response = self.iot_client.attach_policy(
                policyName=policy_name,
                target=cert_arn
            )
            logger.info(f"Attached policy {policy_name} to certificate")
            return response
        except ClientError as e:
            logger.error(f"Failed to attach policy: {e}")
            raise

    def attach_certificate_to_thing(self, thing_name: str,
                                   certificate_arn: str) -> Dict[str, Any]:
        """Attach a certificate to a thing."""
        try:
            response = self.iot_client.attach_thing_principal(
                thingName=thing_name,
                principal=certificate_arn
            )
            logger.info(f"Attached certificate to thing: {thing_name}")
            return response
        except ClientError as e:
            logger.error(f"Failed to attach certificate to thing: {e}")
            raise

    def create_provisioning_template(self, template_name: str,
                                    template_body: Dict[str, Any]) -> Dict[str, Any]:
        """Create a device provisioning template."""
        try:
            response = self.iot_client.create_provisioning_template(
                templateName=template_name,
                description=f"Provisioning template: {template_name}",
                enabled=True,
                templateBody=json.dumps(template_body),
                roleArn=template_body.get("roleArn")
            )
            logger.info(f"Created provisioning template: {template_name}")
            return response
        except ClientError as e:
            logger.error(f"Failed to create provisioning template: {e}")
            raise
