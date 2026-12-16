"""Unit tests for Budget Manager"""

import pytest
import sys
from pathlib import Path
from unittest.mock import Mock, patch, MagicMock
from botocore.exceptions import ClientError
import pandas as pd

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent.parent))

from python.budget import BudgetManager
from python.exceptions import BudgetError, ValidationError, AWSAPIError


@pytest.mark.unit
class TestBudgetManager:
    """Test suite for BudgetManager"""
    
    @pytest.fixture
    def budget_manager(self, logger):
        """Create BudgetManager instance"""
        with patch("python.budget.budget_manager.AWSClient"):
            return BudgetManager(region="us-east-1", logger=logger)
    
    def test_init(self, budget_manager):
        """Test BudgetManager initialization"""
        assert budget_manager.region == "us-east-1"
        assert budget_manager.logger is not None
        assert budget_manager.aws_client is not None
    
    def test_create_cost_budget_success(self, budget_manager):
        """Test successful budget creation"""
        budget_manager.aws_client.get_account_id = Mock(return_value="123456789012")
        budget_manager.aws_client.budgets_client.create_budget = Mock()
        
        result = budget_manager.create_cost_budget(
            budget_name="test-budget",
            amount=1000.0,
            subscribers=[{"SubscriptionType": "EMAIL", "Address": "test@example.com"}]
        )
        
        assert result is True
        budget_manager.aws_client.budgets_client.create_budget.assert_called_once()
    
    def test_create_cost_budget_invalid_amount(self, budget_manager):
        """Test budget creation with invalid amount"""
        with pytest.raises(ValidationError):
            budget_manager.create_cost_budget(
                budget_name="test-budget",
                amount=-100.0
            )
    
    def test_create_cost_budget_aws_error(self, budget_manager):
        """Test budget creation with AWS error"""
        budget_manager.aws_client.get_account_id = Mock(return_value="123456789012")
        error_response = {"Error": {"Code": "AccessDenied"}}
        budget_manager.aws_client.budgets_client.create_budget = Mock(
            side_effect=ClientError(error_response, "CreateBudget")
        )
        
        with pytest.raises(BudgetError):
            budget_manager.create_cost_budget(
                budget_name="test-budget",
                amount=1000.0
            )
    
    def test_get_budget_status_success(self, budget_manager):
        """Test getting budget status"""
        budget_manager.aws_client.get_account_id = Mock(return_value="123456789012")
        budget_manager.aws_client.budgets_client.describe_budgets = Mock(
            return_value={
                "Budgets": [{
                    "BudgetName": "test-budget",
                    "BudgetLimit": {"Amount": "1000.00"},
                    "CalculatedSpend": {
                        "ActualSpend": {"Amount": "500.00"}
                    },
                    "TimeUnit": "MONTHLY"
                }]
            }
        )
        
        result = budget_manager.get_budget_status("test-budget")
        
        assert result["name"] == "test-budget"
        assert result["limit"] == 1000.0
        assert result["spent"] == 500.0
    
    def test_get_budget_status_not_found(self, budget_manager):
        """Test getting budget status for non-existent budget"""
        budget_manager.aws_client.get_account_id = Mock(return_value="123456789012")
        budget_manager.aws_client.budgets_client.describe_budgets = Mock(
            return_value={"Budgets": []}
        )
        
        with pytest.raises(BudgetError):
            budget_manager.get_budget_status("non-existent-budget")
    
    def test_get_cost_by_service(self, budget_manager):
        """Test getting cost by service"""
        budget_manager.aws_client.get_cost_and_usage = Mock(
            return_value={
                "ResultsByTime": [{
                    "Groups": [
                        {
                            "Keys": ["Amazon Elastic Compute Cloud - Compute"],
                            "Metrics": {"BlendedCost": {"Amount": "500.00"}}
                        },
                        {
                            "Keys": ["Amazon Simple Storage Service"],
                            "Metrics": {"BlendedCost": {"Amount": "100.00"}}
                        }
                    ]
                }]
            }
        )
        
        result = budget_manager.get_cost_by_service("2024-01-01", "2024-01-31")
        
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 2
        assert "Service" in result.columns
        assert "Cost" in result.columns
