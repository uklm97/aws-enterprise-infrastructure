"""Tests for Metrics Collector"""
import pytest
from python.monitoring.metrics_collector import MetricsCollector


class TestMetricsCollector:
    """Test Metrics Collector functionality"""

    def test_initialization(self, primary_region):
        """Test Metrics Collector initialization"""
        collector = MetricsCollector(primary_region)
        assert collector.region == primary_region

    def test_collect_metrics(self, primary_region):
        """Test metrics collection"""
        collector = MetricsCollector(primary_region)
        metrics = collector.collect_metrics()
        
        assert "region" in metrics
        assert "timestamp" in metrics
        assert "rto_minutes" in metrics
        assert "rpo_minutes" in metrics
        assert "failover_count" in metrics
        assert metrics["region"] == primary_region

    def test_metrics_values(self, primary_region):
        """Test metrics have expected values"""
        collector = MetricsCollector(primary_region)
        metrics = collector.collect_metrics()
        
        assert metrics["rto_minutes"] == 15
        assert metrics["rpo_minutes"] == 5
        assert metrics["failover_count"] == 0

    def test_report_metrics(self, primary_region):
        """Test metrics reporting"""
        collector = MetricsCollector(primary_region)
        metrics = collector.collect_metrics()
        
        result = collector.report_metrics(metrics)
        
        assert result["status"] == "reported"
        assert "timestamp" in result
        assert result["metrics_count"] == len(metrics)

    def test_report_empty_metrics(self, primary_region):
        """Test reporting empty metrics"""
        collector = MetricsCollector(primary_region)
        result = collector.report_metrics({})
        
        assert result["status"] == "reported"
        assert result["metrics_count"] == 0

    def test_get_rto_compliance(self, primary_region):
        """Test RTO compliance check"""
        collector = MetricsCollector(primary_region)
        compliance = collector.get_rto_compliance()
        
        assert "rto_minutes" in compliance
        assert "actual_minutes" in compliance
        assert "compliant" in compliance
        assert compliance["compliant"] is True
        assert compliance["actual_minutes"] <= compliance["rto_minutes"]

    def test_get_rpo_compliance(self, primary_region):
        """Test RPO compliance check"""
        collector = MetricsCollector(primary_region)
        compliance = collector.get_rpo_compliance()
        
        assert "rpo_minutes" in compliance
        assert "actual_minutes" in compliance
        assert "compliant" in compliance
        assert compliance["compliant"] is True
        assert compliance["actual_minutes"] <= compliance["rpo_minutes"]

    def test_metrics_timestamp_format(self, primary_region):
        """Test metrics timestamp format"""
        collector = MetricsCollector(primary_region)
        metrics = collector.collect_metrics()
        
        # Should be ISO format
        assert "T" in metrics["timestamp"]
        assert len(metrics["timestamp"]) > 10

    def test_multiple_metrics_collections(self, primary_region):
        """Test multiple metrics collections"""
        collector = MetricsCollector(primary_region)
        
        for _ in range(3):
            metrics = collector.collect_metrics()
            assert "region" in metrics
            assert metrics["region"] == primary_region

    def test_metrics_reporting_multiple(self, primary_region):
        """Test reporting multiple metrics collections"""
        collector = MetricsCollector(primary_region)
        
        for i in range(3):
            metrics = collector.collect_metrics()
            result = collector.report_metrics(metrics)
            assert result["status"] == "reported"
