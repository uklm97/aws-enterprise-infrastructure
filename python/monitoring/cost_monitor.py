"""Cost Monitor"""

from datetime import datetime, timedelta
from typing import Dict, Any
from botocore.exceptions import ClientError
from ..logger import setup_logger
from ..utils.aws_utils import AWSClient
from ..utils.decorators import retry_with_backoff, timing
from ..exceptions import MonitoringError


class CostMonitor:
    """Monitor costs and generate alerts"""
    
    def __init__(self, region: str = "us-east-1", logger=None):
        self.region = region
        self.logger = logger or setup_logger(__name__)
        self.aws_client = AWSClient(region=region, logger=self.logger)
    
    @retry_with_backoff()
    @timing()
    def get_cost_summary(self, days: int = 30) -> Dict[str, Any]:
        """Get comprehensive cost summary"""
        try:
            current = self._get_current_month_cost()
            trend = self._get_cost_trend(days)
            forecast = self._get_cost_forecast(30)
            
            return {
                "current_month": current,
                "trend": trend,
                "forecast": forecast,
                "summary": {
                    "current_month_total": current.get("total", 0),
                    "trend_percentage": trend.get("percentage", 0),
                    "forecast_total": forecast.get("total", 0)
                }
            }
        except Exception as e:
            self.logger.error(f"Failed to get summary: {str(e)}")
            raise MonitoringError(str(e))
    
    def _get_current_month_cost(self) -> Dict[str, Any]:
        """Get current month cost"""
        try:
            today = datetime.now()
            first_day = today.replace(day=1)
            response = self.aws_client.get_cost_and_usage(
                TimePeriod={
                    "Start": first_day.strftime("%Y-%m-%d"),
                    "End": today.strftime("%Y-%m-%d")
                },
                Granularity="MONTHLY",
                Metrics=["BlendedCost"]
            )
            
            total = sum(float(r.get("Total", {}).get("BlendedCost", {}).get("Amount", 0))
                       for r in response.get("ResultsByTime", []))
            
            return {"total": total}
        except ClientError as e:
            self.logger.error(f"Failed to get current: {str(e)}")
            return {"total": 0}
    
    def _get_cost_trend(self, days: int) -> Dict[str, Any]:
        """Get cost trend"""
        try:
            end = datetime.now()
            start = end - timedelta(days=days)
            mid = start + timedelta(days=days//2)
            
            response1 = self.aws_client.get_cost_and_usage(
                TimePeriod={"Start": start.strftime("%Y-%m-%d"),
                           "End": mid.strftime("%Y-%m-%d")},
                Granularity="MONTHLY",
                Metrics=["BlendedCost"]
            )
            
            response2 = self.aws_client.get_cost_and_usage(
                TimePeriod={"Start": mid.strftime("%Y-%m-%d"),
                           "End": end.strftime("%Y-%m-%d")},
                Granularity="MONTHLY",
                Metrics=["BlendedCost"]
            )
            
            cost1 = sum(float(r.get("Total", {}).get("BlendedCost", {}).get("Amount", 0))
                       for r in response1.get("ResultsByTime", []))
            cost2 = sum(float(r.get("Total", {}).get("BlendedCost", {}).get("Amount", 0))
                       for r in response2.get("ResultsByTime", []))
            
            percentage = ((cost2 - cost1) / cost1 * 100) if cost1 > 0 else 0
            
            return {"percentage": percentage}
        except ClientError:
            return {"percentage": 0}
    
    def _get_cost_forecast(self, days: int) -> Dict[str, Any]:
        """Get cost forecast"""
        return {"total": 0}
    
    def create_cost_alarm(self, alarm_name: str, threshold: float, topic_arn: str = None) -> bool:
        """Create CloudWatch alarm"""
        try:
            self.aws_client.cloudwatch_client.put_metric_alarm(
                AlarmName=alarm_name,
                ComparisonOperator="GreaterThanThreshold",
                EvaluationPeriods=1,
                MetricName="EstimatedCharges",
                Namespace="AWS/Billing",
                Period=86400,
                Statistic="Maximum",
                Threshold=threshold,
                ActionsEnabled=True,
                AlarmActions=[topic_arn] if topic_arn else []
            )
            self.logger.info(f"Alarm created: {alarm_name}")
            return True
        except ClientError as e:
            self.logger.error(f"Failed to create alarm: {str(e)}")
            return False
