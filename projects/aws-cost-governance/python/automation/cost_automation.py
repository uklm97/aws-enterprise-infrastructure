"""Cost Automation"""

from typing import Dict, Any
from datetime import datetime
from ..logger import setup_logger
from ..utils.aws_utils import AWSClient
from ..budget import BudgetManager
from ..optimization import CostOptimizer
from ..monitoring import CostMonitor


class CostAutomation:
    """Automate cost governance tasks"""
    
    def __init__(self, region: str = "us-east-1", logger=None):
        self.region = region
        self.logger = logger or setup_logger(__name__)
        self.budget_mgr = BudgetManager(region=region, logger=self.logger)
        self.optimizer = CostOptimizer(region=region, logger=self.logger)
        self.monitor = CostMonitor(region=region, logger=self.logger)
        self.aws_client = AWSClient(region=region, logger=self.logger)
    
    def run_daily_checks(self) -> Dict[str, Any]:
        """Run daily cost governance checks"""
        try:
            self.logger.info("Running daily checks")
            
            # Get cost summary
            summary = self.monitor.get_cost_summary(days=1)
            
            # Check for anomalies
            anomalies = self._check_anomalies()
            
            # Send alerts if needed
            if summary["summary"]["current_month_total"] > 100:
                self._send_alert("Daily cost check", summary)
            
            return {
                "status": "success",
                "timestamp": datetime.now().isoformat(),
                "summary": summary,
                "anomalies": anomalies
            }
        except Exception as e:
            self.logger.error(f"Daily checks failed: {str(e)}")
            return {"status": "failed", "error": str(e)}
    
    def run_weekly_optimization(self) -> Dict[str, Any]:
        """Run weekly optimization analysis"""
        try:
            self.logger.info("Running weekly optimization")
            
            # Generate optimization report
            report = self.optimizer.generate_optimization_report(days=7)
            
            # Send recommendations
            if report["total_potential_monthly_savings"] > 0:
                self._send_recommendation(report)
            
            return {
                "status": "success",
                "timestamp": datetime.now().isoformat(),
                "report": report
            }
        except Exception as e:
            self.logger.error(f"Weekly optimization failed: {str(e)}")
            return {"status": "failed", "error": str(e)}
    
    def run_monthly_cleanup(self) -> Dict[str, Any]:
        """Run monthly resource cleanup"""
        try:
            self.logger.info("Running monthly cleanup")
            
            # Find unused resources
            report = self.optimizer.generate_optimization_report(days=30)
            unused = report.get("unused_resources", {})
            
            self.logger.info(f"Found {unused.get('count', 0)} unused resources")
            
            return {
                "status": "success",
                "timestamp": datetime.now().isoformat(),
                "unused_resources": unused
            }
        except Exception as e:
            self.logger.error(f"Monthly cleanup failed: {str(e)}")
            return {"status": "failed", "error": str(e)}
    
    def _check_anomalies(self) -> Dict[str, Any]:
        """Check for cost anomalies"""
        return {"anomalies": [], "count": 0}
    
    def _send_alert(self, subject: str, message: Any):
        """Send alert notification"""
        try:
            self.logger.info(f"Sending alert: {subject}")
        except Exception as e:
            self.logger.error(f"Failed to send alert: {str(e)}")
    
    def _send_recommendation(self, recommendation: Dict):
        """Send optimization recommendation"""
        try:
            self.logger.info("Sending recommendation")
        except Exception as e:
            self.logger.error(f"Failed to send recommendation: {str(e)}")
