"""Tests for Replication Manager"""
import pytest
from python.data_replication.replication_manager import ReplicationManager


class TestReplicationManager:
    """Test Replication Manager functionality"""

    def test_initialization(self, primary_region, secondary_region):
        """Test Replication Manager initialization"""
        manager = ReplicationManager(primary_region, secondary_region)
        
        assert manager.primary_region == primary_region
        assert manager.secondary_region == secondary_region
        assert manager.replication_enabled is True

    def test_start_replication(self, primary_region, secondary_region):
        """Test replication start"""
        manager = ReplicationManager(primary_region, secondary_region)
        resources = ["db-1", "db-2", "s3-bucket-1"]
        
        result = manager.start_replication(resources)
        
        assert result["status"] == "replication_started"
        assert result["resources"] == len(resources)
        assert result["primary_region"] == primary_region
        assert result["secondary_region"] == secondary_region

    def test_start_replication_empty_list(self, primary_region, secondary_region):
        """Test replication start with empty resource list"""
        manager = ReplicationManager(primary_region, secondary_region)
        result = manager.start_replication([])
        
        assert result["status"] == "replication_started"
        assert result["resources"] == 0

    def test_stop_replication(self, primary_region, secondary_region):
        """Test stopping replication"""
        manager = ReplicationManager(primary_region, secondary_region)
        manager.replication_enabled = True
        
        result = manager.stop_replication()
        
        assert result["status"] == "replication_stopped"
        assert manager.replication_enabled is False

    def test_check_replication_status(self, primary_region, secondary_region):
        """Test replication status check"""
        manager = ReplicationManager(primary_region, secondary_region)
        status = manager.check_replication_status()
        
        assert "status" in status
        assert "replication_lag_seconds" in status
        assert "last_check" in status
        assert "replication_enabled" in status
        assert status["replication_enabled"] is True

    def test_replication_status_after_stop(self, primary_region, secondary_region):
        """Test replication status after stopping"""
        manager = ReplicationManager(primary_region, secondary_region)
        manager.stop_replication()
        
        status = manager.check_replication_status()
        assert status["replication_enabled"] is False

    def test_get_replication_metrics(self, primary_region, secondary_region):
        """Test getting replication metrics"""
        manager = ReplicationManager(primary_region, secondary_region)
        metrics = manager.get_replication_metrics()
        
        assert "total_replicated_gb" in metrics
        assert "replication_throughput_mbps" in metrics
        assert "lag_ms" in metrics
        assert "timestamp" in metrics

    def test_replication_lag_acceptable(self, primary_region, secondary_region):
        """Test replication lag is within acceptable limits"""
        manager = ReplicationManager(primary_region, secondary_region)
        status = manager.check_replication_status()
        
        # RPO is typically 5 minutes = 300 seconds
        rpo_seconds = 300
        assert status["replication_lag_seconds"] <= rpo_seconds

    def test_multiple_replication_cycles(self, primary_region, secondary_region):
        """Test multiple replication start/stop cycles"""
        manager = ReplicationManager(primary_region, secondary_region)
        resources = ["resource-1", "resource-2"]
        
        # First cycle
        manager.start_replication(resources)
        assert manager.replication_enabled is True
        
        manager.stop_replication()
        assert manager.replication_enabled is False
        
        # Second cycle
        manager.start_replication(resources)
        assert manager.replication_enabled is True

    def test_metrics_consistency(self, primary_region, secondary_region):
        """Test metrics consistency over time"""
        manager = ReplicationManager(primary_region, secondary_region)
        
        metrics1 = manager.get_replication_metrics()
        metrics2 = manager.get_replication_metrics()
        
        # Metrics should be consistent
        assert metrics1["total_replicated_gb"] == metrics2["total_replicated_gb"]
        assert metrics1["replication_throughput_mbps"] == metrics2["replication_throughput_mbps"]
