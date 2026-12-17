"""Unit tests for Experiment Manager"""
import pytest
from unittest.mock import Mock, patch
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../python'))

from experiments.experiment_manager import ExperimentManager


class TestExperimentManager:
    """Test cases for Experiment Manager"""
    
    @pytest.fixture
    def manager(self):
        """Create experiment manager instance"""
        with patch('boto3.client'):
            return ExperimentManager(region='us-east-1')
    
    def test_initialization(self, manager):
        """Test manager initialization"""
        assert manager.region == 'us-east-1'
        assert manager.sagemaker_client is not None
    
    def test_create_model_comparison_report(self, manager):
        """Test creating model comparison report"""
        models = [
            {'name': 'Model1', 'accuracy': 0.85},
            {'name': 'Model2', 'accuracy': 0.87}
        ]
        result = manager.create_model_comparison_report(models)
        
        assert 'created_at' in result
        assert result['total_models'] == 2
        assert len(result['models']) == 2
        assert 'comparison_metrics' in result
    
    def test_create_ab_testing_framework(self, manager):
        """Test creating A/B testing framework"""
        config = {
            'name': 'ab_test_1',
            'description': 'Model A/B test'
        }
        result = manager.create_ab_testing_framework(config)
        
        assert result['name'] == 'ab_test_1'
        assert result['status'] == 'active'
        assert 'created_at' in result


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
