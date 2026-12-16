"""Budget Manager for AWS Cost Governance"""

from typing import Dict, List, Optional, Any
from botocore.exceptions import ClientError
import pandas as pd
from ..logger import setup_logger
from ..utils.aws_utils import AWSClient
from ..utils.decorators import retry_with_backoff, timing
from ..utils.validators import validate_budget_amount
from ..exceptions import BudgetError, AWSAPIError, ValidationError


class BudgetManager:
    """Manage AWS budgets with cost tracking"""
    
    def __init__(self, region: str = "us-east-1", logger=None):
        """Initialize Budget Manager"""
        self.region = region
        self.logger = logger or setup_logger(__name__)
        self.aws_client = AWSClient(region=region, logger=self.logger)
    
    @retry_with_backoff()
    @timing()
    def create_cost_budget(self, budget_name: str, amount: float, 
                          time_unit: str = "MONTHLY",
                          subscribers: List[Dict[str, str]] = None) -> bool:
        """Create a cost budget"""
        # Validate inputs before API calls
        validate_budget_amount(amount)
        
        try:
            account_id = self.aws_client.get_account_id()
            budget_config = {
                "AccountId": account_id,
                "Budget": {
                    "BudgetName": budget_name,
                    "BudgetLimit": {"Amount": str(amount), "Unit": "USD"},
                    "TimeUnit": time_unit,
                    "BudgetType": "COST",
                }
            }
            
            if subscribers:
                budget_config["NotificationsWithSubscribers"] = [{
                    "Notification": {
                        "NotificationType": "ACTUAL",
                        "ComparisonOperator": "GREATER_THAN",
                        "Threshold": 80,
                        "ThresholdType": "PERCENTAGE"
                    },
                    "Subscribers": subscribers
                }]
            
            self.aws_client.budgets_client.create_budget(**budget_config)
            self.logger.info(f"Budget '{budget_name}' created")
            return True
        except ClientError as e:
            raise BudgetError(f"Failed to create budget: {str(e)}")
    
    @retry_with_backoff()
    def get_budget_status(self, budget_name: str) -> Dict[str, Any]:
        """Get budget status"""
        try:
            account_id = self.aws_client.get_account_id()
            response = self.aws_client.budgets_client.describe_budgets(
                AccountId=account_id)
            
            for budget in response.get("Budgets", []):
                if budget["BudgetName"] == budget_name:
                    calc_spend = budget.get("CalculatedSpend", {})
                    return {
                        "name": budget_name,
                        "limit": float(budget["BudgetLimit"]["Amount"]),
                        "spent": float(calc_spend.get("ActualSpend", {}).get("Amount", 0)),
                        "time_unit": budget["TimeUnit"],
                    }
            raise BudgetError(f"Budget '{budget_name}' not found")
        except ClientError as e:
            raise BudgetError(f"Failed to get budget status: {str(e)}")
    
    @retry_with_backoff()
    def get_cost_by_service(self, start_date: str, end_date: str) -> pd.DataFrame:
        """Get cost breakdown by service"""
        try:
            response = self.aws_client.get_cost_and_usage(
                TimePeriod={"Start": start_date, "End": end_date},
                Granularity="DAILY",
                Metrics=["BlendedCost"],
                GroupBy=[{"Type": "DIMENSION", "Key": "SERVICE"}]
            )
            
            data = []
            for result in response.get("ResultsByTime", []):
                for group in result.get("Groups", []):
                    service = group["Keys"][0]
                    cost = float(group["Metrics"]["BlendedCost"]["Amount"])
                    data.append({"Service": service, "Cost": cost})
            
            return pd.DataFrame(data) if data else pd.DataFrame()
        except ClientError as e:
            raise AWSAPIError(f"Failed to get cost by service: {str(e)}")
