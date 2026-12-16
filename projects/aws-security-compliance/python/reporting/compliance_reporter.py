"""Compliance Reporter - Automated compliance reporting and analytics"""
import logging
import json
from datetime import datetime
from typing import Dict, Any, List

logger = logging.getLogger(__name__)


class ComplianceReporter:
    """Automated compliance reporting and analytics."""

    def __init__(self, region_name: str = "us-east-1") -> None:
        self.region_name = region_name
        logger.info(f"Initialized ComplianceReporter")

    def generate_compliance_report(self,
                                  compliance_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate compliance report."""
        try:
            passed = sum(1 for v in compliance_data.values() 
                        if v.get("status") == "PASS")
            failed = sum(1 for v in compliance_data.values() 
                        if v.get("status") == "FAIL")
            
            report = {
                "report_id": f"compliance_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}",
                "generated_at": datetime.utcnow().isoformat(),
                "region": self.region_name,
                "summary": {
                    "total_checks": len(compliance_data),
                    "passed_checks": passed,
                    "failed_checks": failed
                },
                "details": compliance_data
            }
            logger.info(f"Report generated: {report['report_id']}")
            return report
        except Exception as e:
            logger.error(f"Error generating report: {str(e)}")
            return {}

    def generate_executive_summary(self,
                                   report: Dict[str, Any]) -> Dict[str, Any]:
        """Generate executive summary."""
        try:
            summary = report.get("summary", {})
            total = summary.get("total_checks", 0)
            passed = summary.get("passed_checks", 0)
            
            compliance_percentage = (passed / total * 100) if total > 0 else 0
            
            if compliance_percentage >= 95:
                risk_level = "LOW"
            elif compliance_percentage >= 80:
                risk_level = "MEDIUM"
            else:
                risk_level = "HIGH"
            
            return {
                "report_id": report.get("report_id"),
                "compliance_percentage": compliance_percentage,
                "total_checks": total,
                "passed_checks": passed,
                "failed_checks": summary.get("failed_checks", 0),
                "risk_level": risk_level
            }
        except Exception as e:
            logger.error(f"Error generating summary: {str(e)}")
            return {}

    def generate_recommendations(self,
                                report: Dict[str, Any]) -> List[str]:
        """Generate recommendations based on failed checks."""
        try:
            recommendations = []
            details = report.get("details", {})
            
            for check, result in details.items():
                if result.get("status") == "FAIL":
                    recommendations.append(f"Address failing check: {check}")
            
            return recommendations[:5]
        except Exception as e:
            logger.error(f"Error generating recommendations: {str(e)}")
            return []

    def export_report_json(self, report: Dict[str, Any],
                          filename: str) -> bool:
        """Export report to JSON file."""
        try:
            with open(filename, "w") as f:
                json.dump(report, f, indent=2)
            logger.info(f"Report exported to {filename}")
            return True
        except Exception as e:
            logger.error(f"Error exporting report: {str(e)}")
            return False

    def calculate_compliance_trend(self,
                                   historical_reports: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Calculate compliance trend from historical reports."""
        try:
            if not historical_reports:
                return {}
            
            percentages = [r.get("summary", {}).get("compliance_percentage", 0) 
                          for r in historical_reports]
            
            return {
                "current": percentages[-1] if percentages else 0,
                "average": sum(percentages) / len(percentages) if percentages else 0,
                "trend": "improving" if percentages[-1] > percentages[0] else "declining"
            }
        except Exception as e:
            logger.error(f"Error calculating trend: {str(e)}")
            return {}
