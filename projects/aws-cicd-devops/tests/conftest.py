"""Pytest Configuration and Fixtures for Test Suite"""

import pytest
from unittest.mock import Mock, MagicMock, patch
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))


@pytest.fixture
def mock_boto3():
    """Fixture for mocking boto3 clients"""
    with patch('boto3.client') as mock_client:
        yield mock_client


@pytest.fixture
def mock_codepipeline_client():
    """Fixture for mocked CodePipeline client"""
    client = MagicMock()
    client.create_pipeline = MagicMock(return_value={'pipeline': {'name': 'test-pipeline'}})
    client.get_pipeline_state = MagicMock(return_value={
        'pipelineName': 'test-pipeline',
        'stageStates': [
            {
                'stageName': 'Source',
                'latestExecution': {'status': 'Succeeded'}
            }
        ],
        'updated': '2024-01-01T00:00:00Z'
    })
    client.start_pipeline_execution = MagicMock(return_value={'pipelineExecutionId': 'exec-123'})
    client.list_pipeline_executions = MagicMock(return_value={
        'pipelineExecutionSummaries': [
            {
                'pipelineExecutionId': 'exec-123',
                'status': 'Succeeded',
                'startTime': '2024-01-01T00:00:00Z',
                'lastUpdateTime': '2024-01-01T00:05:00Z'
            }
        ]
    })
    client.delete_pipeline = MagicMock(return_value={})
    return client


@pytest.fixture
def mock_codebuild_client():
    """Fixture for mocked CodeBuild client"""
    client = MagicMock()
    client.create_project = MagicMock(return_value={
        'project': {
            'name': 'test-build-project',
            'arn': 'arn:aws:codebuild:us-east-1:123456789:project/test'
        }
    })
    client.start_build = MagicMock(return_value={
        'build': {
            'id': 'build-123',
            'status': 'IN_PROGRESS'
        }
    })
    client.batch_get_builds = MagicMock(return_value={
        'builds': [
            {
                'id': 'build-123',
                'buildStatus': 'SUCCEEDED',
                'currentPhase': 'COMPLETED',
                'startTime': '2024-01-01T00:00:00Z',
                'endTime': '2024-01-01T00:05:00Z',
                'duration': 300,
                'logs': {'deepLink': 'https://console.aws.amazon.com/...'}
            }
        ]
    })
    client.stop_build = MagicMock(return_value={})
    client.delete_project = MagicMock(return_value={})
    client.list_builds_for_project = MagicMock(return_value={'ids': ['build-123']})
    return client


@pytest.fixture
def mock_codedeploy_client():
    """Fixture for mocked CodeDeploy client"""
    client = MagicMock()
    client.create_application = MagicMock(return_value={'applicationId': 'app-123'})
    client.create_deployment_group = MagicMock(return_value={'deploymentGroupId': 'dg-123'})
    client.create_deployment = MagicMock(return_value={'deploymentId': 'dep-123'})
    client.get_deployment = MagicMock(return_value={
        'deploymentInfo': {
            'deploymentId': 'dep-123',
            'applicationName': 'test-app',
            'deploymentGroupName': 'test-dg',
            'status': 'Succeeded',
            'statusMessage': 'Deployment succeeded',
            'createTime': '2024-01-01T00:00:00Z',
            'startTime': '2024-01-01T00:00:00Z',
            'completeTime': '2024-01-01T00:05:00Z',
            'deploymentConfigName': 'CodeDeployDefault.OneAtATime',
            'revision': {'revisionType': 'S3', 's3Location': {'bucket': 'my-bucket', 'key': 'my-app.zip'}}
        }
    })
    client.stop_deployment = MagicMock(return_value={})
    client.delete_application = MagicMock(return_value={})
    return client
