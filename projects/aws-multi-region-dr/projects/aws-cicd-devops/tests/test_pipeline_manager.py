"""Unit Tests for PipelineManager"""

import pytest
from unittest.mock import patch, MagicMock
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from python.pipeline_management.pipeline_manager import PipelineManager


class TestPipelineManager:
    """Test suite for PipelineManager class"""

    @patch('boto3.client')
    def test_pipeline_manager_initialization(self, mock_boto3):
        """Test PipelineManager initialization"""
        manager = PipelineManager(region='us-east-1')
        assert manager.region == 'us-east-1'
        assert manager.codepipeline_client is not None

    @patch('boto3.client')
    def test_create_pipeline(self, mock_boto3, mock_codepipeline_client, mock_iam_client, mock_s3_client):
        """Test pipeline creation"""
        with patch.object(PipelineManager, '_get_account_id', return_value='123456789'):
            with patch.object(PipelineManager, '_create_pipeline_role', return_value='arn:aws:iam::123456789:role/pipeline-role'):
                with patch.object(PipelineManager, '_create_build_role', return_value='arn:aws:iam::123456789:role/build-role'):
                    with patch.object(PipelineManager, '_create_artifact_bucket', return_value='test-bucket'):
                        manager = PipelineManager()
                        manager.codepipeline_client = mock_codepipeline_client
                        
                        config = {
                            'repository_name': 'test-repo',
                            'branch_name': 'main',
                            'source_provider': 'CodeCommit'
                        }
                        
                        result = manager.create_pipeline('test-pipeline', config)
                        assert result == 'test-pipeline'

    @patch('boto3.client')
    def test_start_pipeline_execution(self, mock_boto3, mock_codepipeline_client):
        """Test starting pipeline execution"""
        manager = PipelineManager()
        manager.codepipeline_client = mock_codepipeline_client
        
        result = manager.start_pipeline_execution('test-pipeline')
        assert result == 'exec-123'

    @patch('boto3.client')
    def test_get_pipeline_status(self, mock_boto3, mock_codepipeline_client):
        """Test getting pipeline status"""
        manager = PipelineManager()
        manager.codepipeline_client = mock_codepipeline_client
        
        status = manager.get_pipeline_status('test-pipeline')
        assert status['pipeline_name'] == 'test-pipeline'
        assert 'stage_states' in status

    @patch('boto3.client')
    def test_delete_pipeline(self, mock_boto3, mock_codepipeline_client):
        """Test deleting pipeline"""
        manager = PipelineManager()
        manager.codepipeline_client = mock_codepipeline_client
        
        result = manager.delete_pipeline('test-pipeline')
        assert result is True

    @patch('boto3.client')
    def test_validate_pipeline_config_missing_fields(self, mock_boto3):
        """Test validation with missing required fields"""
        manager = PipelineManager()
        
        with pytest.raises(ValueError):
            manager._validate_pipeline_config({})

    @patch('boto3.client')
    def test_pipeline_execution_history(self, mock_boto3, mock_codepipeline_client):
        """Test getting pipeline execution history"""
        manager = PipelineManager()
        manager.codepipeline_client = mock_codepipeline_client
        
        history = manager.get_pipeline_execution_history('test-pipeline')
        assert len(history) > 0
        assert 'execution_id' in history[0]
        assert 'status' in history[0]
