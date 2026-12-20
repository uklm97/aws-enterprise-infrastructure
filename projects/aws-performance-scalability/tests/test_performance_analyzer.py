"""
Unit tests for Performance Analyzer module
"""
import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from python.performance_analyzer import PerformanceAnalyzer


class TestPerformanceAnalyzer(unittest.TestCase):
    """Test cases for PerformanceAnalyzer class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.analyzer = PerformanceAnalyzer()
    
    def test_response_time_analysis(self):
        """Test response time analysis"""
        response_times = [0.1, 0.2, 0.15, 0.25, 0.3, 0.12, 0.18, 0.22]
        result = self.analyzer.analyze_response_time(response_times)
        
        self.assertIn('mean', result)
        self.assertIn('median', result)
        self.assertIn('p95', result)
        self.assertIn('p99', result)
        self.assertGreater(result['p99'], result['mean'])
    
    def test_empty_response_time(self):
        """Test response time analysis with empty data"""
        result = self.analyzer.analyze_response_time([])
        self.assertEqual(result, {})
    
    def test_bottleneck_detection_high_cpu(self):
        """Test bottleneck detection - high CPU"""
        bottlenecks = self.analyzer.detect_bottlenecks(
            cpu_util=85, memory_util=50, disk_io=30, network_io=40
        )
        
        self.assertTrue(any('CPU' in b for b in bottlenecks))
    
    def test_bottleneck_detection_high_memory(self):
        """Test bottleneck detection - high memory"""
        bottlenecks = self.analyzer.detect_bottlenecks(
            cpu_util=50, memory_util=90, disk_io=30, network_io=40
        )
        
        self.assertTrue(any('memory' in b.lower() for b in bottlenecks))
    
    def test_bottleneck_detection_no_issues(self):
        """Test bottleneck detection - no issues"""
        bottlenecks = self.analyzer.detect_bottlenecks(
            cpu_util=50, memory_util=60, disk_io=30, network_io=40
        )
        
        self.assertEqual(len(bottlenecks), 0)
    
    def test_capacity_recommendation_scale_up(self):
        """Test capacity recommendation - scale up"""
        recommended = self.analyzer.calculate_capacity_recommendation(
            current_capacity=5, utilization=85
        )
        
        self.assertGreater(recommended, 5)
    
    def test_capacity_recommendation_scale_down(self):
        """Test capacity recommendation - scale down"""
        recommended = self.analyzer.calculate_capacity_recommendation(
            current_capacity=10, utilization=30
        )
        
        self.assertLess(recommended, 10)
    
    def test_capacity_recommendation_maintain(self):
        """Test capacity recommendation - maintain"""
        recommended = self.analyzer.calculate_capacity_recommendation(
            current_capacity=5, utilization=65
        )
        
        self.assertEqual(recommended, 5)
    
    def test_generate_report(self):
        """Test report generation"""
        metrics = {
            'response_times': [0.1, 0.2, 0.15],
            'cpu_util': 75,
            'memory_util': 70,
            'current_capacity': 5,
            'utilization': 75
        }
        
        report = self.analyzer.generate_report(metrics)
        
        self.assertIn('summary', report)
        self.assertIn('bottlenecks', report)
        self.assertIn('recommendations', report)
        self.assertIn('capacity_planning', report)
    
    def test_compare_performance(self):
        """Test performance comparison"""
        baseline = {
            'response_time': 0.2,
            'throughput': 100,
            'error_rate': 0.5
        }
        current = {
            'response_time': 0.3,
            'throughput': 80,
            'error_rate': 0.8
        }
        
        comparison = self.analyzer.compare_performance(baseline, current)
        
        self.assertIn('metrics', comparison)
        # Response time should show degradation
        self.assertGreater(comparison['metrics']['response_time']['pct_change'], 0)
        # Throughput should show degradation
        self.assertLess(comparison['metrics']['throughput']['change'], 0)


if __name__ == '__main__':
    unittest.main()
