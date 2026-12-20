"""
Unit tests for Load Tester module
"""
import unittest
from unittest.mock import patch, MagicMock
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from python.load_tester import LoadTester


class TestLoadTester(unittest.TestCase):
    """Test cases for LoadTester class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.endpoint = "http://localhost:8000"
        self.tester = LoadTester(endpoint=self.endpoint)
    
    @patch('python.load_tester.requests.get')
    def test_single_request_success(self, mock_get):
        """Test successful single request"""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_get.return_value = mock_response
        
        result = self.tester.single_request('/', 'GET')
        
        self.assertTrue(result['success'])
        self.assertEqual(result['status_code'], 200)
        self.assertIn('response_time', result)
    
    @patch('python.load_tester.requests.get')
    def test_single_request_failure(self, mock_get):
        """Test failed single request"""
        mock_get.side_effect = Exception("Connection error")
        
        result = self.tester.single_request('/', 'GET')
        
        self.assertFalse(result['success'])
        self.assertIn('error', result)
    
    @patch('python.load_tester.requests.get')
    def test_load_test_calculation(self, mock_get):
        """Test load test statistics calculation"""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_get.return_value = mock_response
        
        result = self.tester.run_load_test(
            num_requests=10,
            num_threads=5,
            path='/'
        )
        
        self.assertIn('total_requests', result)
        self.assertIn('throughput', result)
        self.assertIn('avg_response_time', result)
        self.assertIn('success_rate', result)
        self.assertEqual(result['total_requests'], 10)
    
    def test_percentile_calculation(self):
        """Test percentile calculation"""
        data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        
        p50 = LoadTester._percentile(data, 50)
        p95 = LoadTester._percentile(data, 95)
        p99 = LoadTester._percentile(data, 99)
        
        self.assertGreater(p95, p50)
        self.assertGreaterEqual(p99, p95)  # p99 may equal p95 for small datasets
    
    def test_empty_percentile(self):
        """Test percentile with empty data"""
        p50 = LoadTester._percentile([], 50)
        self.assertEqual(p50, 0)


if __name__ == '__main__':
    unittest.main()
