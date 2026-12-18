#!/usr/bin/env python3
"""
Unit tests for AWS Data Analytics Platform managers.
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from python.data_ingestion.s3_manager import S3Manager
from python.streaming.kinesis_manager import KinesisManager
from python.etl_pipelines.glue_manager import GlueManager
from python.ml.sagemaker_manager import SageMakerManager
from python.analytics.redshift_manager import RedshiftManager


class TestS3Manager(unittest.TestCase):
    """Test S3Manager."""
    
    @patch('python.data_ingestion.s3_manager.boto3.client')
    def setUp(self, mock_boto_client):
        """Set up test fixtures."""
        self.s3_manager = S3Manager()
    
    def test_init(self):
        """Test S3Manager initialization."""
        self.assertEqual(self.s3_manager.region, 'us-east-1')
        self.assertIsNotNone(self.s3_manager.s3_client)
    
    @patch.object(S3Manager, 's3_client')
    def test_create_data_lake_bucket(self, mock_client):
        """Test creating data lake bucket."""
        mock_client.create_bucket = MagicMock()
        mock_client.put_public_access_block = MagicMock()
        
        result = self.s3_manager.create_data_lake_bucket('test-bucket')
        
        self.assertTrue(result)
        mock_client.create_bucket.assert_called_once()


class TestKinesisManager(unittest.TestCase):
    """Test KinesisManager."""
    
    @patch('python.streaming.kinesis_manager.boto3.client')
    def setUp(self, mock_boto_client):
        """Set up test fixtures."""
        self.kinesis_manager = KinesisManager()
    
    def test_init(self):
        """Test KinesisManager initialization."""
        self.assertEqual(self.kinesis_manager.region, 'us-east-1')
        self.assertIsNotNone(self.kinesis_manager.kinesis_client)


class TestGlueManager(unittest.TestCase):
    """Test GlueManager."""
    
    @patch('python.etl_pipelines.glue_manager.boto3.client')
    def setUp(self, mock_boto_client):
        """Set up test fixtures."""
        self.glue_manager = GlueManager()
    
    def test_init(self):
        """Test GlueManager initialization."""
        self.assertEqual(self.glue_manager.region, 'us-east-1')
        self.assertIsNotNone(self.glue_manager.glue_client)


class TestSageMakerManager(unittest.TestCase):
    """Test SageMakerManager."""
    
    @patch('python.ml.sagemaker_manager.boto3.client')
    def setUp(self, mock_boto_client):
        """Set up test fixtures."""
        self.sagemaker_manager = SageMakerManager()
    
    def test_init(self):
        """Test SageMakerManager initialization."""
        self.assertEqual(self.sagemaker_manager.region, 'us-east-1')
        self.assertIsNotNone(self.sagemaker_manager.sagemaker_client)


class TestRedshiftManager(unittest.TestCase):
    """Test RedshiftManager."""
    
    @patch('python.analytics.redshift_manager.boto3.client')
    def setUp(self, mock_boto_client):
        """Set up test fixtures."""
        self.redshift_manager = RedshiftManager()
    
    def test_init(self):
        """Test RedshiftManager initialization."""
        self.assertEqual(self.redshift_manager.region, 'us-east-1')
        self.assertIsNotNone(self.redshift_manager.redshift_client)


if __name__ == '__main__':
    unittest.main()
