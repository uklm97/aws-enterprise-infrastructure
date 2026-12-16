"""Zero-Trust Network Security Module - Network segmentation and access control"""
import boto3
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


class ZeroTrustNetwork:
    """Zero-Trust Network Security implementation."""

    def __init__(self, region_name: str = "us-east-1") -> None:
        self.region_name = region_name
        self.ec2_client = boto3.client("ec2", region_name=region_name)
        logger.info(f"Initialized ZeroTrustNetwork")

    def create_security_group(self, name: str, description: str,
                             vpc_id: str) -> Dict[str, Any]:
        """Create a security group."""
        try:
            response = self.ec2_client.create_security_group(
                GroupName=name,
                Description=description,
                VpcId=vpc_id)
            logger.info(f"Security group {name} created: {response['GroupId']}")
            return response
        except Exception as e:
            logger.error(f"Error creating security group: {str(e)}")
            return {}

    def add_security_group_rule(self, group_id: str, protocol: str,
                               port: int, cidr: str = "0.0.0.0/0",
                               ingress: bool = True) -> bool:
        """Add security group rule."""
        try:
            if ingress:
                self.ec2_client.authorize_security_group_ingress(
                    GroupId=group_id,
                    IpPermissions=[{
                        "IpProtocol": protocol,
                        "FromPort": port,
                        "ToPort": port,
                        "IpRanges": [{"CidrIp": cidr}]
                    }])
            else:
                self.ec2_client.authorize_security_group_egress(
                    GroupId=group_id,
                    IpPermissions=[{
                        "IpProtocol": protocol,
                        "FromPort": port,
                        "ToPort": port,
                        "IpRanges": [{"CidrIp": cidr}]
                    }])
            logger.info(f"Rule added to {group_id}")
            return True
        except Exception as e:
            logger.error(f"Error adding rule: {str(e)}")
            return False

    def get_vpc_flow_logs_status(self, vpc_id: str) -> Dict[str, Any]:
        """Get VPC Flow Logs status."""
        try:
            response = self.ec2_client.describe_flow_logs(
                Filter=[{"Name": "resource-id", "Values": [vpc_id]}])
            flow_logs = response.get("FlowLogs", [])
            return {
                "vpc_id": vpc_id,
                "flow_logs_enabled": len(flow_logs) > 0,
                "flow_logs_count": len(flow_logs)
            }
        except Exception as e:
            logger.error(f"Error checking flow logs: {str(e)}")
            return {}

    def enable_vpc_flow_logs(self, vpc_id: str, log_group: str) -> bool:
        """Enable VPC Flow Logs."""
        try:
            self.ec2_client.create_flow_logs(
                ResourceType="VPC",
                ResourceIds=[vpc_id],
                TrafficType="ALL",
                LogDestinationType="cloud-watch-logs",
                LogGroupName=log_group,
                DeliverLogsPermissionIam="default")
            logger.info(f"VPC Flow Logs enabled for {vpc_id}")
            return True
        except Exception as e:
            logger.error(f"Error enabling flow logs: {str(e)}")
            return False

    def list_security_groups(self, vpc_id: str) -> List[Dict[str, Any]]:
        """List security groups in VPC."""
        try:
            response = self.ec2_client.describe_security_groups(
                Filters=[{"Name": "vpc-id", "Values": [vpc_id]}])
            return response.get("SecurityGroups", [])
        except Exception as e:
            logger.error(f"Error listing security groups: {str(e)}")
            return []
