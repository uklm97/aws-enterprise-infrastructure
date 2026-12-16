"""
Comprehensive tests for ECRManager.

Tests cover repository management, image operations, and lifecycle policies.
"""

import pytest
import sys
import os
import json
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'python'))

from container_registry import ECRManager


class TestECRManager:
    """Test suite for ECRManager."""

    def setup_method(self):
        """Setup test fixtures before each test."""
        self.manager = ECRManager(region='us-east-1')
        self.repo_name = 'test-repo'

    def test_manager_initialization(self):
        """Test ECRManager initialization."""
        assert self.manager.region == 'us-east-1'
        assert self.manager.ecr_client is not None

    def test_create_default_lifecycle_policy(self):
        """Test creating default lifecycle policy."""
        policy = self.manager.create_default_lifecycle_policy()

        assert 'rules' in policy
        assert len(policy['rules']) > 0
        assert all('rulePriority' in rule for rule in policy['rules'])

    def test_list_repositories(self):
        """Test listing ECR repositories."""
        with patch.object(self.manager.ecr_client, 'describe_repositories') as mock_desc:
            mock_desc.return_value = {
                'repositories': [
                    {
                        'repositoryName': 'repo1',
                        'repositoryUri': 'account.dkr.ecr.us-east-1.amazonaws.com/repo1',
                        'registryId': '123456789012',
                        'repositoryArn': 'arn:aws:ecr:us-east-1:123456789012:repository/repo1',
                        'createdAt': '2023-01-01',
                        'imageTagMutability': 'MUTABLE',
                        'imageScanningConfiguration': {'scanOnPush': True}
                    }
                ]
            }

            repos = self.manager.list_repositories()

            assert len(repos) == 1
            assert repos[0]['repositoryName'] == 'repo1'

    def test_get_authorization_token(self):
        """Test getting ECR authorization token."""
        import base64
        
        with patch.object(self.manager.ecr_client, 'get_authorization_token') as mock_token:
            token_data = base64.b64encode(b'AWS:token123').decode('utf-8')
            mock_token.return_value = {
                'authorizationData': [
                    {
                        'authorizationToken': token_data,
                        'proxyEndpoint': 'https://account.dkr.ecr.us-east-1.amazonaws.com'
                    }
                ]
            }

            auth = self.manager.get_authorization_token()

            assert auth['username'] == 'AWS'
            assert 'registry_url' in auth

    def test_delete_images_by_tag(self):
        """Test deleting images by tag."""
        with patch.object(self.manager, 'list_images') as mock_list:
            with patch.object(self.manager.ecr_client, 'batch_delete_image') as mock_delete:
                mock_list.return_value = [
                    {'image_digest': 'sha256:1234', 'image_tags': ['v1.0', 'latest']},
                    {'image_digest': 'sha256:5678', 'image_tags': ['v1.0']}
                ]
                mock_delete.return_value = {'imageIds': []}

                result = self.manager.delete_images_by_tag(self.repo_name, 'v1.0')

                assert result is True
                mock_delete.assert_called_once()

    def test_delete_repository(self):
        """Test deleting ECR repository."""
        with patch.object(self.manager.ecr_client, 'delete_repository') as mock_delete:
            result = self.manager.delete_repository(self.repo_name, force=True)

            assert result is True
            mock_delete.assert_called_once()


if __name__ == '__main__':
    pytest.main([__file__, '-v', '--tb=short'])
