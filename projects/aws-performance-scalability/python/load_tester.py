"""
Load Testing Module - Automated load testing and performance testing
"""
import requests
import time
import statistics
from typing import Dict, List, Any
from concurrent.futures import ThreadPoolExecutor, as_completed
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LoadTester:
    """Performs load testing on target endpoints"""
    
    def __init__(self, endpoint: str, timeout: int = 30):
        """Initialize Load Tester"""
        self.endpoint = endpoint
        self.timeout = timeout
        self.results = []
    
    def single_request(self, path: str = '', method: str = 'GET') -> Dict[str, Any]:
        """Execute a single HTTP request"""
        try:
            start_time = time.time()
            url = f"{self.endpoint}{path}"
            
            if method == 'GET':
                response = requests.get(url, timeout=self.timeout)
            elif method == 'POST':
                response = requests.post(url, timeout=self.timeout)
            elif method == 'PUT':
                response = requests.put(url, timeout=self.timeout)
            else:
                response = requests.delete(url, timeout=self.timeout)
            
            elapsed = time.time() - start_time
            
            return {
                'status_code': response.status_code,
                'response_time': elapsed,
                'success': 200 <= response.status_code < 300,
                'url': url,
                'timestamp': time.time()
            }
        except requests.exceptions.Timeout:
            return {'status_code': 0, 'response_time': self.timeout, 
                    'success': False, 'error': 'Timeout'}
        except Exception as e:
            return {'status_code': 0, 'response_time': 0,
                    'success': False, 'error': str(e)}
    
    def run_load_test(self, num_requests: int, num_threads: int = 10,
                     path: str = '', method: str = 'GET') -> Dict[str, Any]:
        """Run load test with multiple concurrent requests"""
        logger.info(f"Starting load test: {num_requests} requests with {num_threads} threads")
        
        self.results = []
        start_time = time.time()
        
        with ThreadPoolExecutor(max_workers=num_threads) as executor:
            futures = [executor.submit(self.single_request, path, method) 
                      for _ in range(num_requests)]
            
            for future in as_completed(futures):
                self.results.append(future.result())
        
        total_time = time.time() - start_time
        return self._calculate_statistics(total_time)
    
    def _calculate_statistics(self, total_time: float) -> Dict[str, Any]:
        """Calculate statistics from load test results"""
        successful = [r for r in self.results if r['success']]
        failed = [r for r in self.results if not r['success']]
        response_times = [r['response_time'] for r in successful]
        
        return {
            'total_requests': len(self.results),
            'successful_requests': len(successful),
            'failed_requests': len(failed),
            'success_rate': (len(successful) / len(self.results) * 100) if self.results else 0,
            'total_time': total_time,
            'throughput': len(self.results) / total_time if total_time > 0 else 0,
            'avg_response_time': statistics.mean(response_times) if response_times else 0,
            'min_response_time': min(response_times) if response_times else 0,
            'max_response_time': max(response_times) if response_times else 0,
            'p95_response_time': self._percentile(response_times, 95),
            'p99_response_time': self._percentile(response_times, 99),
        }
    
    @staticmethod
    def _percentile(data: List[float], percentile: int) -> float:
        """Calculate percentile"""
        if not data:
            return 0
        sorted_data = sorted(data)
        index = (percentile / 100) * len(sorted_data)
        if index == int(index):
            return sorted_data[int(index) - 1]
        return sorted_data[int(index)]
    
    def run_stress_test(self, max_requests: int, increment: int = 10,
                       duration: int = 60, path: str = '') -> List[Dict[str, Any]]:
        """Run stress test - gradually increase load"""
        logger.info(f"Starting stress test with max {max_requests} requests")
        stress_results = []
        
        for num_requests in range(increment, max_requests + 1, increment):
            logger.info(f"Testing with {num_requests} concurrent requests")
            result = self.run_load_test(num_requests, num_threads=min(num_requests, 50), path=path)
            result['concurrent_requests'] = num_requests
            stress_results.append(result)
            
            if result['success_rate'] < 50:
                logger.warning("Success rate dropped below 50%, stopping stress test")
                break
        
        return stress_results
