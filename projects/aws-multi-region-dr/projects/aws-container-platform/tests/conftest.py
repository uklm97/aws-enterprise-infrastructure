"""
Pytest configuration and fixtures for AWS Container Platform testing.

This file provides common test fixtures and mocking utilities for all tests.
"""

import pytest
import os
import sys
from moto import mock_eks, mock_ec2, mock_iam, mock_ecr, mock_cloudwatch, mock_kms
from unittest.mock import Mock, patch, MagicMock

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))


@pytest.fixture
def aws_credentials():
    """Mock AWS credentials for testing."""
    os.environ['AWS_ACCESS_KEY_ID'] = 'testing'
    os.environ['AWS_SECRET_ACCESS_KEY'] = 'testing'
    os.environ['AWS_SECURITY_TOKEN'] = 'testing'
    os.environ['AWS_SESSION_TOKEN'] = 'testing'
    os.environ['AWS_DEFAULT_REGION'] = 'us-east-1'


@pytest.fixture
def eks_mock(aws_credentials):
    """Mock EKS service."""
    with mock_eks(), mock_ec2(), mock_iam(), mock_cloudwatch(), mock_kms():
        yield


@pytest.fixture
def ecr_mock(aws_credentials):
    """Mock ECR service."""
    with mock_ecr(), mock_iam(), mock_kms():
        yield


@pytest.fixture
def kubernetes_mock():
    """Mock Kubernetes client."""
    with patch('kubernetes.config.load_kube_config'), \
         patch('kubernetes.client.CoreV1Api') as mock_core, \
         patch('kubernetes.client.AppsV1Api') as mock_apps, \
         patch('kubernetes.client.NetworkingV1Api') as mock_net:
        yield {
            'core': mock_core,
            'apps': mock_apps,
            'networking': mock_net
        }


@pytest.fixture
def prometheus_mock():
    """Mock Prometheus subprocess calls."""
    with patch('subprocess.run') as mock_run:
        mock_run.return_value = Mock(returncode=0, stdout='', stderr='')
        yield mock_run


@pytest.fixture
def test_cluster_config():
    """Test EKS cluster configuration."""
    return {
        'cluster_name': 'test-cluster',
        'region': 'us-east-1',
        'kubernetes_version': '1.27',
        'subnet_ids': ['subnet-12345', 'subnet-67890'],
        'endpoint_public_access': True,
        'endpoint_private_access': True,
        'enabled_log_types': ['api', 'audit', 'authenticator', 'controllerManager', 'scheduler'],
        'tags': {
            'Environment': 'test',
            'Project': 'aws-container-platform'
        }
    }


@pytest.fixture
def test_nodegroup_config():
    """Test EKS node group configuration."""
    return {
        'nodegroup_name': 'test-nodegroup',
        'instance_types': ['t3.medium'],
        'capacity_type': 'ON_DEMAND',
        'min_size': 1,
        'max_size': 3,
        'desired_size': 2,
        'subnet_ids': ['subnet-12345', 'subnet-67890'],
        'disk_size': 50,
        'tags': {
            'Environment': 'test'
        }
    }


@pytest.fixture
def test_deployment_config():
    """Test Kubernetes deployment configuration."""
    return {
        'name': 'test-app',
        'replicas': 2,
        'labels': {
            'app': 'test-app',
            'version': 'v1.0.0'
        },
        'containers': [
            {
                'name': 'test-app-container',
                'image': 'nginx:1.21',
                'ports': [
                    {'port': 80, 'name': 'http', 'protocol': 'TCP'}
                ],
                'requests': {'cpu': '100m', 'memory': '128Mi'},
                'limits': {'cpu': '500m', 'memory': '512Mi'}
            }
        ],
        'service': {
            'name': 'test-app-service',
            'selector': {'app': 'test-app'},
            'ports': [
                {'port': 80, 'target_port': 80, 'protocol': 'TCP'}
            ],
            'type': 'ClusterIP'
        }
    }


@pytest.fixture
def test_ecr_config():
    """Test ECR repository configuration."""
    return {
        'repository_name': 'test-repo',
        'image_tag_mutability': 'MUTABLE',
        'scan_on_push': True,
        'lifecycle_policy': {
            'rules': [
                {
                    'rulePriority': 1,
                    'description': 'Keep last 10 images',
                    'selection': {
                        'tagStatus': 'tagged',
                        'tagPrefixList': ['v'],
                        'countType': 'imageCountMoreThan',
                        'countNumber': 10
                    },
                    'action': {'type': 'expire'}
                }
            ]
        }
    }


@pytest.fixture
def mock_boto3_client():
    """Mock boto3 client."""
    with patch('boto3.client') as mock_client:
        yield mock_client


@pytest.fixture
def mock_subprocess():
    """Mock subprocess module."""
    with patch('subprocess.run') as mock_run, \
         patch('subprocess.CalledProcessError', Exception):
        yield mock_run
