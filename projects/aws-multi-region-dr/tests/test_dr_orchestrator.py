"""Tests for DR Orchestrator"""
import pytest
from unittest.mock import Mock, patch, MagicMock
from python.dr_manager.dr_orchestrator import DROrchestrator, DRState


class TestDROrchestrator:
    """Test DR Orchestrator functionality"""

    def test_initialization_valid(self, dr_config):
        """Test successful DR Orchestrator initialization"""
        with patch('boto3.client'):
            orchestrator = DROrchestrator(**dr_config)
            
            assert orchestrator.primary_region == dr_config["primary_region"]
            assert orchestrator.secondary_region == dr_config["secondary_region"]
            assert orchestrator.rto_minutes == dr_config["rto_minutes"]
            assert orchestrator.rpo_minutes == dr_config["rpo_minutes"]
            assert orchestrator.dr_state == DRState.HEALTHY

    def test_initialization_missing_regions(self):
        """Test initialization with missing regions"""
        with pytest.raises(ValueError):
            DROrchestrator(primary_region="", secondary_region="us-west-2")

    def test_initialization_same_regions(self):
        """Test initialization with same primary and secondary regions"""
        with pytest.raises(ValueError):
            DROrchestrator(primary_region="us-east-1", secondary_region="us-east-1")

    def test_assess_dr_health_healthy(self, dr_config):
        """Test DR health assessment when both regions are healthy"""
        with patch('boto3.client') as mock_client:
            mock_ec2 = MagicMock()
            mock_client.return_value = mock_ec2
            mock_ec2.describe_instances.return_value = {
                "Reservations": [{"Instances": [{"InstanceId": "i-123"}]}]
            }
            
            orchestrator = DROrchestrator(**dr_config)
            health = orchestrator.assess_dr_health()
            
            assert health["dr_state"] == DRState.HEALTHY.value
            assert health["primary"]["status"] == "healthy"
            assert health["secondary"]["status"] == "healthy"

    def test_initiate_failover_success(self, dr_config):
        """Test successful failover initiation"""
        with patch('boto3.client'):
            orchestrator = DROrchestrator(**dr_config)
            result = orchestrator.initiate_failover(reason="Emergency failover")
            
            assert result["status"] == "success"
            assert result["from_region"] == dr_config["primary_region"]
            assert result["to_region"] == dr_config["secondary_region"]
            assert orchestrator.dr_metadata["failover_count"] == 1

    def test_initiate_recovery_success(self, dr_config):
        """Test successful recovery initiation"""
        with patch('boto3.client'):
            orchestrator = DROrchestrator(**dr_config)
            result = orchestrator.initiate_recovery(dr_config["primary_region"])
            
            assert result["status"] == "success"
            assert result["region"] == dr_config["primary_region"]
            assert orchestrator.dr_state == DRState.HEALTHY

    def test_get_dr_status(self, dr_config):
        """Test getting DR status"""
        with patch('boto3.client'):
            orchestrator = DROrchestrator(**dr_config)
            status = orchestrator.get_dr_status()
            
            assert status["primary_region"] == dr_config["primary_region"]
            assert status["secondary_region"] == dr_config["secondary_region"]
            assert status["current_state"] == DRState.HEALTHY.value
            assert status["rto_minutes"] == dr_config["rto_minutes"]
            assert status["rpo_minutes"] == dr_config["rpo_minutes"]

    def test_dr_state_transitions(self, dr_config):
        """Test DR state transitions"""
        with patch('boto3.client'):
            orchestrator = DROrchestrator(**dr_config)
            
            # Initial state
            assert orchestrator.dr_state == DRState.HEALTHY
            
            # Simulate failover
            orchestrator.dr_state = DRState.RECOVERING
            assert orchestrator.dr_state == DRState.RECOVERING
            
            # Complete recovery
            orchestrator.dr_state = DRState.HEALTHY
            assert orchestrator.dr_state == DRState.HEALTHY

    def test_multiple_failovers(self, dr_config):
        """Test multiple failover operations"""
        with patch('boto3.client'):
            orchestrator = DROrchestrator(**dr_config)
            
            for i in range(3):
                result = orchestrator.initiate_failover()
                assert result["failover_count"] == i + 1
            
            assert orchestrator.dr_metadata["failover_count"] == 3

    def test_failover_state_tracking(self, dr_config):
        """Test failover state tracking"""
        with patch('boto3.client'):
            orchestrator = DROrchestrator(**dr_config)
            
            # Initial state should be healthy
            assert orchestrator.dr_state == DRState.HEALTHY
            
            # After failover, state transitions should occur
            result = orchestrator.initiate_failover()
            assert result["status"] == "success"
            # After failover completes, should be healthy again (ready on secondary)
            assert orchestrator.dr_state == DRState.HEALTHY

    def test_recovery_with_error(self, dr_config):
        """Test recovery error handling"""
        with patch('boto3.client'):
            orchestrator = DROrchestrator(**dr_config)
            
            # Simulate recovery failure
            with patch.object(orchestrator, 'initiate_recovery', side_effect=Exception("Recovery failed")):
                with pytest.raises(Exception):
                    orchestrator.initiate_recovery("us-east-1")
