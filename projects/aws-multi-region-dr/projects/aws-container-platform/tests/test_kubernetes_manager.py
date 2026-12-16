"""
Comprehensive tests for KubernetesManager.

Tests cover deployment, service, and ingress management.
"""

import pytest
import sys
import os
from unittest.mock import patch, MagicMock, Mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'python'))

from container_orchestration import KubernetesManager


class TestKubernetesManager:
    """Test suite for KubernetesManager."""

    def setup_method(self):
        """Setup test fixtures before each test."""
        with patch('kubernetes.config.load_kube_config'), \
             patch('kubernetes.client.CoreV1Api'), \
             patch('kubernetes.client.AppsV1Api'), \
             patch('kubernetes.client.NetworkingV1Api'), \
             patch('kubernetes.client.RbacAuthorizationV1Api'), \
             patch('kubernetes.client.StorageV1Api'):
            
            self.manager = KubernetesManager()

    def test_manager_initialization(self):
        """Test KubernetesManager initialization."""
        assert self.manager is not None
        assert self.manager.v1 is not None
        assert self.manager.apps_v1 is not None

    def test_create_namespace(self):
        """Test creating Kubernetes namespace."""
        with patch.object(self.manager.v1, 'create_namespace') as mock_create:
            mock_create.return_value = None

            result = self.manager.create_namespace('test-ns')

            assert result is True
            mock_create.assert_called_once()

    def test_scale_deployment(self):
        """Test scaling deployment."""
        with patch.object(self.manager.apps_v1, 'patch_namespaced_deployment_scale') as mock_patch:
            mock_patch.return_value = None

            result = self.manager.scale_deployment('default', 'test-app', 5)

            assert result is True
            mock_patch.assert_called_once()

    def test_delete_deployment(self):
        """Test deleting deployment."""
        with patch.object(self.manager.apps_v1, 'delete_namespaced_deployment') as mock_delete:
            mock_delete.return_value = None

            result = self.manager.delete_deployment('default', 'test-app')

            assert result is True
            mock_delete.assert_called_once()

    def test_delete_service(self):
        """Test deleting service."""
        with patch.object(self.manager.v1, 'delete_namespaced_service') as mock_delete:
            mock_delete.return_value = None

            result = self.manager.delete_service('default', 'test-service')

            assert result is True
            mock_delete.assert_called_once()

    def test_create_configmap(self):
        """Test creating ConfigMap."""
        with patch.object(self.manager.v1, 'create_namespaced_config_map') as mock_create:
            mock_create.return_value = None

            data = {'key1': 'value1', 'key2': 'value2'}
            result = self.manager.create_configmap('default', 'test-cm', data)

            assert result is True
            mock_create.assert_called_once()

    def test_create_secret(self):
        """Test creating Secret."""
        with patch.object(self.manager.v1, 'create_namespaced_secret') as mock_create:
            mock_create.return_value = None

            data = {'key1': 'value1', 'key2': 'value2'}
            result = self.manager.create_secret('default', 'test-secret', data)

            assert result is True
            mock_create.assert_called_once()


if __name__ == '__main__':
    pytest.main([__file__, '-v', '--tb=short'])
