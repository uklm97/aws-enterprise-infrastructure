"""AWS Security Hub Manager - Centralized security findings management"""
import boto3
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
from botocore.exceptions import ClientError

logger = logging.getLogger(__name__)


class SecurityHubManager:
    """AWS Security Hub Manager for centralized security management."""

    def __init__(self, region_name: str = "us-east-1") -> None:
        self.region_name = region_name
        self.securityhub_client = boto3.client("securityhub", region_name=region_name)
        logger.info(f"Initialized SecurityHubManager")

    def enable_security_hub(self, enable_default_standards: bool = True,
                           tags: Optional[Dict[str, str]] = None) -> bool:
        """Enable Security Hub in the account."""
        try:
            if tags is None:
                tags = {"Project": "aws-security-compliance"}
            self.securityhub_client.enable_security_hub(
                EnableDefaultStandards=enable_default_standards, Tags=tags)
            return True
        except ClientError as e:
            return e.response["Error"]["Code"] == "ResourceConflictException"
        except Exception:
            return False

    def get_security_findings(self, severity: Optional[List[str]] = None,
                            days_back: int = 30) -> List[Dict[str, Any]]:
        """Get security findings by criteria."""
        try:
            if severity is None:
                severity = ["CRITICAL", "HIGH"]
            filters = {}
            if severity:
                filters["SeverityLabel"] = [{"Value": s, "Comparison": "EQUALS"} 
                                           for s in severity]
            since_date = datetime.utcnow() - timedelta(days=days_back)
            filters["FirstObservedAt"] = [
                {"Value": since_date.isoformat(), "Comparison": "GREATER_THAN_OR_EQUAL"}]
            
            all_findings = []
            paginator = self.securityhub_client.get_paginator("get_findings")
            for page in paginator.paginate(Filters=filters):
                all_findings.extend(page.get("Findings", []))
            return all_findings
        except Exception as e:
            logger.error(f"Error getting findings: {str(e)}")
            return []

    def get_security_score(self) -> Dict[str, Any]:
        """Calculate security posture score."""
        try:
            findings = self.get_security_findings(severity=None)
            severity_dist = {}
            for f in findings:
                sev = f.get("SeverityLabel", "INFORMATIONAL")
                severity_dist[sev] = severity_dist.get(sev, 0) + 1
            
            score = 100 - (severity_dist.get("CRITICAL", 0) * 40 + 
                          severity_dist.get("HIGH", 0) * 20)
            score = max(0, min(100, score))
            
            return {"security_score": score, "total_findings": len(findings),
                   "severity_distribution": severity_dist}
        except Exception:
            return {"security_score": 0, "total_findings": 0}
