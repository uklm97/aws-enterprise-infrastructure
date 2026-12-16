"""AWS Config Manager - Compliance monitoring and automation"""
import boto3
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


class ConfigManager:
    """AWS Config Manager for compliance monitoring."""

    def __init__(self, region_name: str = "us-east-1") -> None:
        self.region_name = region_name
        self.config_client = boto3.client("config", region_name=region_name)
        logger.info(f"Initialized ConfigManager")

    def enable_config(self) -> bool:
        """Enable AWS Config in the account."""
        try:
            self.config_client.put_config_recording_status(
                ConfigurationRecorderNames=["default"], Recording=True)
            return True
        except Exception as e:
            logger.error(f"Error enabling Config: {str(e)}")
            return False

    def get_compliance_summary(self) -> Dict[str, Any]:
        """Get compliance summary."""
        try:
            response = self.config_client.describe_compliance_by_config_rule()
            compliant = sum(1 for r in response.get("ComplianceByConfigRules", []) 
                           if r.get("Compliance", {}).get("ComplianceType") == "COMPLIANT")
            total = len(response.get("ComplianceByConfigRules", []))
            
            return {
                "total_rules": total,
                "compliant_rules": compliant,
                "non_compliant_rules": total - compliant,
                "compliance_percentage": (compliant / total * 100) if total > 0 else 0
            }
        except Exception as e:
            logger.error(f"Error getting summary: {str(e)}")
            return {}

    def get_non_compliant_resources(self) -> List[Dict[str, Any]]:
        """Get non-compliant resources."""
        try:
            response = self.config_client.describe_compliance_by_config_rule()
            non_compliant = []
            for rule in response.get("ComplianceByConfigRules", []):
                if rule.get("Compliance", {}).get("ComplianceType") != "COMPLIANT":
                    non_compliant.append({"config_rule_name": rule.get("ConfigRuleName")})
            return non_compliant
        except Exception as e:
            logger.error(f"Error getting non-compliant resources: {str(e)}")
            return []

    def put_config_rule(self, rule_name: str, source_identifier: str) -> bool:
        """Create or update a Config rule."""
        try:
            self.config_client.put_config_rule(
                ConfigRule={
                    "ConfigRuleName": rule_name,
                    "Source": {"Owner": "AWS", "SourceIdentifier": source_identifier}
                })
            logger.info(f"Config rule {rule_name} created")
            return True
        except Exception as e:
            logger.error(f"Error creating rule: {str(e)}")
            return False
