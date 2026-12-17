"""Unit tests for MLOps Manager"""
import pytest
from unittest.mock import patch
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../python'))

from mlops.mlops_manager import MLOpsManager


class TestMLOpsManager:
    """Test cases for MLOps Manager"""
    
    @pytest.fixture
    def manager(self):
        """Create MLOps manager instance"""
        with patch('boto3.client'):
            return MLOpsManager(region='us-east-1')
    
    def test_initialization(self, manager):
        """Test manager initialization"""
        assert manager.region == 'us-east-1'
    
    def test_create_ml_workflow(self, manager):
        """Test creating ML workflow"""
        config = {
            'name': 'workflow-1',
            'description': 'Test workflow'
        }
        result = manager.create_ml_workflow(config)
        
        assert result['name'] == 'workflow-1'
        assert result['status'] == 'created'
        assert 'stages' in result
        assert len(result['stages']) > 0
    
    def test_create_ci_cd_pipeline(self, manager):
        """Test creating CI/CD pipeline"""
        config = {
            'name': 'ci-cd-pipeline',
            'description': 'Test CI/CD pipeline'
        }
        result = manager.create_ci_cd_pipeline(config)
        
        assert result['name'] == 'ci-cd-pipeline'
        assert result['status'] == 'created'
        assert 'stages' in result
    
    def test_create_model_versioning(self, manager):
        """Test creating model versioning system"""
        config = {
            'name': 'versioning-system',
            'description': 'Model versioning'
        }
        result = manager.create_model_versioning_system(config)
        
        assert result['name'] == 'versioning-system'
        assert result['versioning_scheme'] == 'semantic'
    
    def test_create_ml_monitoring_dashboard(self, manager):
        """Test creating monitoring dashboard"""
        config = {
            'name': 'monitoring-dashboard',
            'description': 'ML monitoring'
        }
        result = manager.create_ml_monitoring_dashboard(config)
        
        assert result['name'] == 'monitoring-dashboard'
        assert 'metrics' in result


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
