"""Unit tests for core AWS Client"""

import unittest
from unittest.mock import Mock, patch, MagicMock
import logging
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from python.core.aws_client import AWSClient
from python.core.logger import Logger
from python.core.config_manager import ConfigManager


class TestAWSClient(unittest.TestCase):
    """Test AWS Client functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.logger = Logger.setup("test", logging.INFO)
        self.client = AWSClient(region="us-east-1", logger=self.logger)
    
    def test_client_initialization(self):
        """Test AWSClient initialization"""
        self.assertEqual(self.client.region, "us-east-1")
        self.assertIsNotNone(self.client.logger)
        self.assertEqual(self.client._clients, {})
    
    @patch('boto3.client')
    def test_get_client(self, mock_boto_client):
        """Test getting boto3 client"""
        mock_ec2 = MagicMock()
        mock_boto_client.return_value = mock_ec2
        
        client = self.client._get_client('ec2')
        
        self.assertIsNotNone(client)
        mock_boto_client.assert_called_once_with('ec2', region_name='us-east-1')
    
    @patch('boto3.client')
    def test_start_instances(self, mock_boto_client):
        """Test starting instances"""
        mock_ec2 = MagicMock()
        mock_boto_client.return_value = mock_ec2
        
        result = self.client.start_instances(['i-1234567', 'i-7654321'])
        
        self.assertTrue(result)
        mock_ec2.start_instances.assert_called_once()
    
    @patch('boto3.client')
    def test_stop_instances(self, mock_boto_client):
        """Test stopping instances"""
        mock_ec2 = MagicMock()
        mock_boto_client.return_value = mock_ec2
        
        result = self.client.stop_instances(['i-1234567'])
        
        self.assertTrue(result)
        mock_ec2.stop_instances.assert_called_once()
    
    def test_start_instances_empty_list(self):
        """Test starting with empty instance list"""
        result = self.client.start_instances([])
        self.assertFalse(result)
    
    def test_stop_instances_empty_list(self):
        """Test stopping with empty instance list"""
        result = self.client.stop_instances([])
        self.assertFalse(result)


class TestLogger(unittest.TestCase):
    """Test Logger functionality"""
    
    def test_logger_setup(self):
        """Test logger setup"""
        logger = Logger.setup("test_logger", logging.DEBUG)
        self.assertIsNotNone(logger)
        self.assertEqual(logger.level, logging.DEBUG)
    
    def test_logger_name(self):
        """Test logger name"""
        logger = Logger.setup("my_test_logger")
        self.assertEqual(logger.name, "my_test_logger")


class TestConfigManager(unittest.TestCase):
    """Test Configuration Manager"""
    
    def test_config_load_nonexistent(self):
        """Test loading non-existent config file"""
        config = ConfigManager("nonexistent.yaml")
        self.assertEqual(config.config, {})
    
    def test_config_get_nested(self):
        """Test getting nested config values"""
        config = ConfigManager("nonexistent.yaml")
        config.config = {
            "database": {
                "host": "localhost",
                "port": 5432
            }
        }
        
        self.assertEqual(config.get("database.host"), "localhost")
        self.assertEqual(config.get("database.port"), 5432)
    
    def test_config_get_default(self):
        """Test config get with default value"""
        config = ConfigManager("nonexistent.yaml")
        self.assertEqual(config.get("nonexistent.key", "default"), "default")


class TestIntegration(unittest.TestCase):
    """Integration tests"""
    
    def test_full_workflow_mock(self):
        """Test full workflow with mocks"""
        logger = Logger.setup("integration_test")
        client = AWSClient(region="us-east-1", logger=logger)
        
        # Mock the boto3 client
        with patch('boto3.client') as mock_boto_client:
            mock_ec2 = MagicMock()
            mock_boto_client.return_value = mock_ec2
            
            # Mock instance data
            mock_ec2.describe_instances.return_value = {
                'Reservations': [{
                    'Instances': [
                        {
                            'InstanceId': 'i-1234567',
                            'State': {'Name': 'running'},
                            'Tags': [{'Key': 'Environment', 'Value': 'Production'}]
                        }
                    ]
                }]
            }
            
            instances = client.get_instances()
            self.assertEqual(len(instances), 1)
            self.assertEqual(instances[0]['InstanceId'], 'i-1234567')


if __name__ == '__main__':
    unittest.main()
