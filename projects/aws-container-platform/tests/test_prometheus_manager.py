"""
Comprehensive tests for PrometheusManager.

Tests cover Prometheus installation and configuration.
"""

import pytest
import sys
import os
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'python'))

from monitoring import PrometheusManager


class TestPrometheusManager:
    """Test suite for PrometheusManager."""

    def setup_method(self):
        """Setup test fixtures before each test."""
        with patch('boto3.client'):
            self.manager = PrometheusManager(region='us-east-1')

    def test_manager_initialization(self):
        """Test PrometheusManager initialization."""
        assert self.manager is not None
        assert self.manager.region == 'us-east-1'

    def test_create_namespace(self):
        """Test creating Kubernetes namespace."""
        with patch('subprocess.run') as mock_run:
            mock_run.return_value = MagicMock(returncode=0)

            result = self.manager._create_namespace('monitoring')

            assert result is True
            mock_run.assert_called()

    def test_create_service_monitor(self):
        """Test creating ServiceMonitor."""
        config = {
            'metadata': {
                'name': 'test-monitor',
                'namespace': 'monitoring'
            },
            'spec': {
                'selector': {'app': 'test'},
                'endpoints': [{'port': 'metrics'}]
            }
        }

        with patch('subprocess.run') as mock_run:
            mock_run.return_value = MagicMock(returncode=0)

            result = self.manager.create_service_monitor(config)

            assert result is True

    def test_create_prometheus_rule(self):
        """Test creating PrometheusRule."""
        config = {
            'metadata': {
                'name': 'test-rules',
                'namespace': 'monitoring'
            },
            'spec': {
                'groups': [
                    {
                        'name': 'test',
                        'rules': []
                    }
                ]
            }
        }

        with patch('subprocess.run') as mock_run:
            mock_run.return_value = MagicMock(returncode=0)

            result = self.manager.create_prometheus_rule(config)

            assert result is True

    def test_setup_node_exporter(self):
        """Test setting up Node Exporter."""
        with patch('subprocess.run') as mock_run:
            mock_run.return_value = MagicMock(returncode=0)

            result = self.manager.setup_node_exporter('monitoring')

            assert result is True


if __name__ == '__main__':
    pytest.main([__file__, '-v', '--tb=short'])
