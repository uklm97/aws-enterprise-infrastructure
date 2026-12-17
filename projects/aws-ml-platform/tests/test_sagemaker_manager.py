"""Unit tests for SageMaker Manager"""
import pytest
from unittest.mock import Mock, patch, MagicMock
from botocore.exceptions import ClientError
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../python'))

from sagemaker.sagemaker_manager import SageMakerManager


class TestSageMakerManager:
    """Test cases for SageMaker Manager"""
    
    @pytest.fixture
    def manager(self):
        """Create SageMaker manager instance"""
        with patch('boto3.client'):
            return SageMakerManager(region='us-east-1')
    
    def test_initialization(self, manager):
        """Test manager initialization"""
        assert manager.region == 'us-east-1'
        assert manager.sagemaker_client is not None
        assert manager.sts_client is not None
    
    @patch('boto3.client')
    def test_list_training_jobs(self, mock_boto, manager):
        """Test listing training jobs"""
        manager.sagemaker_client.list_training_jobs = Mock(
            return_value={'TrainingJobSummaries': []}
        )
        result = manager.list_training_jobs()
        assert isinstance(result, list)
        manager.sagemaker_client.list_training_jobs.assert_called_once()
    
    @patch('boto3.client')
    def test_list_models(self, mock_boto, manager):
        """Test listing models"""
        manager.sagemaker_client.list_models = Mock(
            return_value={'Models': []}
        )
        result = manager.list_models()
        assert isinstance(result, list)
        manager.sagemaker_client.list_models.assert_called_once()
    
    @patch('boto3.client')
    def test_list_endpoints(self, mock_boto, manager):
        """Test listing endpoints"""
        manager.sagemaker_client.list_endpoints = Mock(
            return_value={'Endpoints': []}
        )
        result = manager.list_endpoints()
        assert isinstance(result, list)
        manager.sagemaker_client.list_endpoints.assert_called_once()
    
    @patch('boto3.client')
    def test_get_account_id(self, mock_boto, manager):
        """Test getting account ID"""
        manager.sts_client.get_caller_identity = Mock(
            return_value={'Account': '123456789012'}
        )
        result = manager.get_account_id()
        assert result == '123456789012'
    
    @patch('boto3.client')
    def test_list_training_jobs_error(self, mock_boto, manager):
        """Test error handling in list_training_jobs"""
        manager.sagemaker_client.list_training_jobs = Mock(
            side_effect=ClientError(
                {'Error': {'Code': 'ServiceUnavailable'}},
                'ListTrainingJobs'
            )
        )
        result = manager.list_training_jobs()
        assert result == []


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
