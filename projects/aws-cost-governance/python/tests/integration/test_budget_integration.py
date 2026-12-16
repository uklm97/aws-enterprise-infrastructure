"""Integration tests for Budget Manager"""

import pytest
from datetime import datetime, timedelta


@pytest.mark.integration
class TestBudgetIntegration:
    """Integration tests for Budget Manager"""
    
    @pytest.mark.skip(reason="Requires AWS credentials")
    def test_create_budget_end_to_end(self):
        """Test end-to-end budget creation"""
        from python.budget import BudgetManager
        
        budget_mgr = BudgetManager()
        result = budget_mgr.create_cost_budget(
            budget_name="integration-test-budget",
            amount=100.0
        )
        assert result is True
    
    @pytest.mark.skip(reason="Requires AWS credentials")
    def test_get_cost_data_end_to_end(self):
        """Test end-to-end cost data retrieval"""
        from python.budget import BudgetManager
        
        budget_mgr = BudgetManager()
        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
        
        result = budget_mgr.get_cost_by_service(start_date, end_date)
        assert result is not None
        assert len(result) >= 0
