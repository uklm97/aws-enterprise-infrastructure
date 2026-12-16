"""Tests for Health Monitor"""
import pytest
from python.dr_manager.health_monitor import HealthMonitor


class TestHealthMonitor:
    """Test Health Monitor functionality"""

    def test_initialization(self, primary_region, secondary_region):
        """Test Health Monitor initialization"""
        monitor = HealthMonitor(primary_region, secondary_region)
        
        assert monitor.primary_region == primary_region
        assert monitor.secondary_region == secondary_region

    def test_monitor_endpoints(self, primary_region, secondary_region):
        """Test endpoint monitoring"""
        monitor = HealthMonitor(primary_region, secondary_region)
        endpoints = ["https://api1.example.com", "https://api2.example.com"]
        
        results = monitor.monitor_endpoints(endpoints)
        
        assert len(results) == 2
        for endpoint in endpoints:
            assert endpoint in results
            assert results[endpoint]["status"] == "healthy"

    def test_monitor_empty_endpoints(self, primary_region, secondary_region):
        """Test monitoring with empty endpoint list"""
        monitor = HealthMonitor(primary_region, secondary_region)
        results = monitor.monitor_endpoints([])
        
        assert results == {}

    def test_check_data_sync_lag(self, primary_region, secondary_region):
        """Test replication lag check"""
        monitor = HealthMonitor(primary_region, secondary_region)
        lag = monitor.check_data_sync_lag()
        
        assert "replication_lag_seconds" in lag
        assert "sync_status" in lag
        assert lag["replication_lag_seconds"] >= 0

    def test_get_health_report(self, primary_region, secondary_region):
        """Test health report generation"""
        monitor = HealthMonitor(primary_region, secondary_region)
        report = monitor.get_health_report()
        
        assert report["primary_region"] == primary_region
        assert report["secondary_region"] == secondary_region
        assert report["overall_health"] == "healthy"
        assert "health_checks_passed" in report
        assert "health_checks_total" in report

    def test_health_metrics_structure(self, primary_region, secondary_region):
        """Test health metrics structure"""
        monitor = HealthMonitor(primary_region, secondary_region)
        report = monitor.get_health_report()
        
        assert "timestamp" in report
        assert "primary_region" in report
        assert "secondary_region" in report
        assert "overall_health" in report
        assert "health_checks_passed" in report
        assert "health_checks_total" in report
