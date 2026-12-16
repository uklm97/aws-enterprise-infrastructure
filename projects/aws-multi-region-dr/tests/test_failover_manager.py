"""Tests for Failover Manager"""
import pytest
from python.failover_orchestration.failover_manager import FailoverManager


class TestFailoverManager:
    """Test Failover Manager functionality"""

    def test_initialization(self, primary_region, secondary_region):
        """Test Failover Manager initialization"""
        manager = FailoverManager(primary_region, secondary_region)
        
        assert manager.primary_region == primary_region
        assert manager.secondary_region == secondary_region
        assert manager.failover_in_progress is False

    def test_execute_failover_active_passive(self, primary_region, secondary_region):
        """Test failover execution with active-passive strategy"""
        manager = FailoverManager(primary_region, secondary_region)
        result = manager.execute_failover(strategy="active-passive")
        
        assert result["status"] == "success"
        assert result["strategy"] == "active-passive"
        assert result["primary"] == primary_region
        assert result["secondary"] == secondary_region

    def test_execute_failover_active_active(self, primary_region, secondary_region):
        """Test failover execution with active-active strategy"""
        manager = FailoverManager(primary_region, secondary_region)
        result = manager.execute_failover(strategy="active-active")
        
        assert result["status"] == "success"
        assert result["strategy"] == "active-active"

    def test_execute_fallback(self, primary_region, secondary_region):
        """Test fallback to primary region"""
        manager = FailoverManager(primary_region, secondary_region)
        result = manager.execute_fallback()
        
        assert result["status"] == "success"
        assert result["region"] == primary_region

    def test_get_failover_status(self, primary_region, secondary_region):
        """Test getting failover status"""
        manager = FailoverManager(primary_region, secondary_region)
        status = manager.get_failover_status()
        
        assert "failover_in_progress" in status
        assert status["primary_region"] == primary_region
        assert status["secondary_region"] == secondary_region
        assert "timestamp" in status

    def test_failover_status_during_failover(self, primary_region, secondary_region):
        """Test failover status during failover operation"""
        manager = FailoverManager(primary_region, secondary_region)
        
        # Simulate failover in progress
        manager.failover_in_progress = True
        status = manager.get_failover_status()
        
        assert status["failover_in_progress"] is True
        
        # Simulate failover completion
        manager.failover_in_progress = False
        status = manager.get_failover_status()
        
        assert status["failover_in_progress"] is False

    def test_multiple_failovers_and_fallbacks(self, primary_region, secondary_region):
        """Test multiple failover and fallback operations"""
        manager = FailoverManager(primary_region, secondary_region)
        
        # First failover
        result1 = manager.execute_failover()
        assert result1["status"] == "success"
        
        # Fallback
        result2 = manager.execute_fallback()
        assert result2["status"] == "success"
        
        # Second failover
        result3 = manager.execute_failover()
        assert result3["status"] == "success"

    def test_failover_with_different_strategies(self, primary_region, secondary_region):
        """Test failover with different strategies"""
        manager = FailoverManager(primary_region, secondary_region)
        strategies = ["active-passive", "active-active", "multi-region"]
        
        for strategy in strategies:
            result = manager.execute_failover(strategy=strategy)
            assert result["strategy"] == strategy
            assert result["status"] == "success"
