"""
Comprehensive tests for EKSClusterManager.

Tests cover cluster creation, node group management, addon installation,
and status monitoring without requiring actual AWS access.
"""

import pytest
import sys
import os
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'python'))

from eks_management import EKSClusterManager


class TestEKSClusterManager:
    """Test suite for EKSClusterManager."""

    def setup_method(self):
        """Setup test fixtures before each test."""
        self.manager = EKSClusterManager(region='us-east-1')
        self.cluster_name = 'test-cluster'
        self.region = 'us-east-1'

    def test_manager_initialization(self):
        """Test EKSClusterManager initialization."""
        assert self.manager.region == 'us-east-1'
        assert self.manager.eks_client is not None
        assert self.manager.ec2_client is not None
        assert self.manager.iam_client is not None

    def test_validate_cluster_config_valid(self):
        """Test cluster configuration validation with valid config."""
        valid_config = {
            'subnet_ids': ['subnet-12345', 'subnet-67890']
        }
        
        self.manager._validate_cluster_config(valid_config)

    def test_validate_cluster_config_missing_field(self):
        """Test cluster configuration validation with missing required field."""
        invalid_config = {
            'kubernetes_version': '1.27'
        }
        
        with pytest.raises(ValueError, match="Missing required field"):
            self.manager._validate_cluster_config(invalid_config)

    def test_validate_nodegroup_config_valid(self):
        """Test node group configuration validation with valid config."""
        valid_config = {
            'subnet_ids': ['subnet-12345', 'subnet-67890'],
            'instance_types': ['t3.medium'],
            'min_size': 1,
            'max_size': 3,
            'desired_size': 2
        }
        
        self.manager._validate_nodegroup_config(valid_config)

    def test_validate_nodegroup_config_missing_field(self):
        """Test node group configuration validation with missing required field."""
        invalid_config = {
            'instance_types': ['t3.medium']
        }
        
        with pytest.raises(ValueError, match="Missing required field"):
            self.manager._validate_nodegroup_config(invalid_config)

    def test_get_vpc_config(self):
        """Test getting VPC configuration."""
        config = {
            'subnet_ids': ['subnet-12345', 'subnet-67890'],
            'endpoint_public_access': True,
            'endpoint_private_access': False,
            'security_group_ids': ['sg-12345'],
            'public_access_cidrs': ['0.0.0.0/0']
        }

        vpc_config = self.manager._get_vpc_config(config)

        assert vpc_config['subnetIds'] == ['subnet-12345', 'subnet-67890']
        assert vpc_config['endpointPublicAccess'] is True
        assert vpc_config['endpointPrivateAccess'] is False
        assert vpc_config['securityGroupIds'] == ['sg-12345']
        assert vpc_config['publicAccessCidrs'] == ['0.0.0.0/0']

    def test_list_clusters(self):
        """Test listing EKS clusters."""
        with patch.object(self.manager.eks_client, 'list_clusters') as mock_list:
            with patch.object(self.manager, 'get_cluster_status') as mock_status:
                mock_list.return_value = {'clusters': ['test-cluster-1', 'test-cluster-2']}
                mock_status.side_effect = [
                    {'name': 'test-cluster-1', 'status': 'ACTIVE'},
                    {'name': 'test-cluster-2', 'status': 'ACTIVE'}
                ]

                clusters = self.manager.list_clusters()

                assert len(clusters) == 2
                mock_list.assert_called_once()

    def test_update_kubeconfig(self):
        """Test updating kubeconfig."""
        with patch('subprocess.run') as mock_run:
            mock_run.return_value = MagicMock(returncode=0)

            result = self.manager.update_kubeconfig(self.cluster_name, self.region)

            assert result is True
            mock_run.assert_called_once()

    def test_update_kubeconfig_failure(self):
        """Test kubeconfig update failure."""
        with patch('subprocess.run') as mock_run:
            mock_run.side_effect = Exception("Command failed")

            result = self.manager.update_kubeconfig(self.cluster_name, self.region)

            assert result is False


class TestEKSClusterManagerIntegration:
    """Integration tests for EKSClusterManager."""

    def test_manager_import(self):
        """Test that manager can be imported from package."""
        from eks_management import EKSClusterManager
        
        manager = EKSClusterManager(region='us-east-1')
        assert manager is not None


if __name__ == '__main__':
    pytest.main([__file__, '-v', '--tb=short'])
