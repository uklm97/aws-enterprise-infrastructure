"""Cost Optimizer"""

from datetime import datetime, timedelta
from typing import Dict, Any
from botocore.exceptions import ClientError
from ..logger import setup_logger
from ..utils.aws_utils import AWSClient
from ..utils.decorators import retry_with_backoff, timing
from ..exceptions import OptimizationError


class CostOptimizer:
    """Analyze costs and provide recommendations"""
    
    def __init__(self, region: str = "us-east-1", logger=None):
        self.region = region
        self.logger = logger or setup_logger(__name__)
        self.aws_client = AWSClient(region=region, logger=self.logger)
    
    @retry_with_backoff()
    @timing()
    def generate_optimization_report(self, days: int = 30) -> Dict[str, Any]:
        """Generate optimization report"""
        try:
            end_date = datetime.now().strftime("%Y-%m-%d")
            start_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
            
            ec2 = self._analyze_ec2_costs(start_date, end_date)
            rds = self._analyze_rds_costs(start_date, end_date)
            unused = self._find_unused_resources()
            
            total_savings = ec2.get("potential_savings", 0) + \
                          rds.get("potential_savings", 0) + \
                          unused.get("monthly_cost", 0)
            
            return {
                "period": {"start": start_date, "end": end_date},
                "total_potential_monthly_savings": total_savings,
                "ec2_analysis": ec2,
                "rds_analysis": rds,
                "unused_resources": unused,
                "generated_at": datetime.now().isoformat()
            }
        except Exception as e:
            self.logger.error(f"Failed: {str(e)}")
            raise OptimizationError(str(e))
    
    def _analyze_ec2_costs(self, start_date: str, end_date: str) -> Dict:
        """Analyze EC2"""
        try:
            response = self.aws_client.get_cost_and_usage(
                TimePeriod={"Start": start_date, "End": end_date},
                Granularity="DAILY",
                Metrics=["BlendedCost"],
                Filter={"Dimensions": {"Key": "SERVICE",
                        "Values": ["Amazon Elastic Compute Cloud - Compute"]}}
            )
            
            total = sum(float(g["Metrics"]["BlendedCost"]["Amount"])
                       for r in response.get("ResultsByTime", [])
                       for g in r.get("Groups", []))
            
            return {"total_cost": total, "potential_savings": total * 0.20}
        except ClientError as e:
            return {"total_cost": 0, "potential_savings": 0}
    
    def _analyze_rds_costs(self, start_date: str, end_date: str) -> Dict:
        """Analyze RDS"""
        try:
            response = self.aws_client.get_cost_and_usage(
                TimePeriod={"Start": start_date, "End": end_date},
                Granularity="DAILY",
                Metrics=["BlendedCost"],
                Filter={"Dimensions": {"Key": "SERVICE",
                        "Values": ["Amazon Relational Database Service"]}}
            )
            
            total = sum(float(g["Metrics"]["BlendedCost"]["Amount"])
                       for r in response.get("ResultsByTime", [])
                       for g in r.get("Groups", []))
            
            return {"total_cost": total, "potential_savings": total * 0.15}
        except ClientError as e:
            return {"total_cost": 0, "potential_savings": 0}
    
    def _find_unused_resources(self) -> Dict:
        """Find unused"""
        try:
            ebs = self._find_ebs()
            eips = self._find_eips()
            return {"monthly_cost": ebs.get("cost", 0) + eips.get("cost", 0),
                   "count": ebs.get("count", 0) + eips.get("count", 0)}
        except Exception:
            return {"monthly_cost": 0, "count": 0}
    
    def _find_ebs(self) -> Dict:
        """Find EBS"""
        try:
            resp = self.aws_client.ec2_client.describe_volumes()
            cost = sum(vol["Size"] * 0.10 for vol in resp.get("Volumes", [])
                      if not vol.get("Attachments"))
            count = len([v for v in resp.get("Volumes", [])
                        if not v.get("Attachments")])
            return {"cost": cost, "count": count}
        except:
            return {"cost": 0, "count": 0}
    
    def _find_eips(self) -> Dict:
        """Find EIPs"""
        try:
            resp = self.aws_client.ec2_client.describe_addresses()
            count = len([a for a in resp.get("Addresses", [])
                        if "InstanceId" not in a])
            return {"cost": count * 3.65, "count": count}
        except:
            return {"cost": 0, "count": 0}
