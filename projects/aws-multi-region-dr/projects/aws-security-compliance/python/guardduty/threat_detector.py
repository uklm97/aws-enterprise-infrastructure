"""AWS GuardDuty Threat Detection and Response"""
import boto3
import logging
from typing import List, Dict, Any, Optional
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)


class ThreatDetector:
    """AWS GuardDuty Threat Detection and automated response."""

    def __init__(self, region_name: str = "us-east-1") -> None:
        self.region_name = region_name
        self.guardduty_client = boto3.client("guardduty", region_name=region_name)
        self.ec2_client = boto3.client("ec2", region_name=region_name)
        logger.info(f"Initialized ThreatDetector")

    def enable_guardduty(self) -> Optional[str]:
        """Enable GuardDuty in the account."""
        try:
            response = self.guardduty_client.create_detector(
                Enable=True, FindingPublishingFrequency="FIFTEEN_MINUTES",
                Tags={"Project": "aws-security-compliance"})
            return response["DetectorId"]
        except ClientError as e:
            if e.response["Error"]["Code"] == "BadRequestException":
                detectors = self.guardduty_client.list_detectors()
                return detectors["DetectorIds"][0] if detectors["DetectorIds"] else None
            logger.error(f"Error: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            return None

    def get_threat_findings(self, severity: float = 4.0) -> List[Dict[str, Any]]:
        """Get threat findings by severity."""
        try:
            detectors = self.guardduty_client.list_detectors()
            if not detectors["DetectorIds"]:
                return []
            
            detector_id = detectors["DetectorIds"][0]
            response = self.guardduty_client.list_findings(
                DetectorId=detector_id,
                FindingCriteria={"Criterion": {"severity": {"Gte": severity}}})
            
            if response["FindingIds"]:
                findings = self.guardduty_client.get_findings(
                    DetectorId=detector_id, FindingIds=response["FindingIds"])
                return findings.get("Findings", [])
            return []
        except Exception as e:
            logger.error(f"Error getting findings: {str(e)}")
            return []

    def respond_to_threat(self, finding: Dict[str, Any]) -> bool:
        """Automated response to threat findings."""
        try:
            threat_type = finding.get("Type", "Unknown")
            if "SSHBruteForce" in threat_type:
                return self._handle_ssh_brute_force(finding)
            return True
        except Exception as e:
            logger.error(f"Error responding to threat: {str(e)}")
            return False

    def _handle_ssh_brute_force(self, finding: Dict[str, Any]) -> bool:
        """Handle SSH brute force attacks."""
        try:
            resources = finding.get("Resource", [])
            for resource in resources:
                if resource.get("ResourceType") == "Instance":
                    instance_id = resource.get("InstanceDetails", {}).get("InstanceId")
                    if instance_id:
                        self.ec2_client.stop_instances(InstanceIds=[instance_id])
                        logger.info(f"Isolated instance {instance_id}")
                        return True
            return True
        except Exception as e:
            logger.error(f"Error handling SSH brute force: {str(e)}")
            return False

    def get_detector_status(self) -> Dict[str, Any]:
        """Get GuardDuty detector status."""
        try:
            detectors = self.guardduty_client.list_detectors()
            if not detectors["DetectorIds"]:
                return {"status": "not_enabled"}
            return {"status": "enabled", "detector_id": detectors["DetectorIds"][0]}
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            return {"status": "error"}
