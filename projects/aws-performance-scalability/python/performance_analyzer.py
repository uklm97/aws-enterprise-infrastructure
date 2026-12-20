"""
Performance Analyzer - Analyzes performance metrics and provides recommendations
"""
import statistics
from typing import Dict, List, Any
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class PerformanceAnalyzer:
    """Analyzes performance data and provides insights"""
    
    def __init__(self):
        """Initialize Performance Analyzer"""
        self.metrics_history = []
    
    def add_metric(self, metric: Dict[str, Any]):
        """Add a performance metric to history"""
        metric['timestamp'] = datetime.now().isoformat()
        self.metrics_history.append(metric)
    
    def analyze_response_time(self, response_times: List[float]) -> Dict[str, Any]:
        """Analyze response time metrics"""
        if not response_times:
            return {}
        
        sorted_times = sorted(response_times)
        
        return {
            'mean': statistics.mean(response_times),
            'median': statistics.median(response_times),
            'stdev': statistics.stdev(response_times) if len(response_times) > 1 else 0,
            'min': min(response_times),
            'max': max(response_times),
            'p50': sorted_times[len(sorted_times) // 2],
            'p95': sorted_times[int(len(sorted_times) * 0.95)] if sorted_times else 0,
            'p99': sorted_times[int(len(sorted_times) * 0.99)] if sorted_times else 0,
        }
    
    def detect_bottlenecks(self, cpu_util: float, memory_util: float,
                          disk_io: float, network_io: float) -> List[str]:
        """Detect potential bottlenecks"""
        bottlenecks = []
        
        if cpu_util > 80:
            bottlenecks.append(f"High CPU utilization: {cpu_util}%")
        if memory_util > 85:
            bottlenecks.append(f"High memory utilization: {memory_util}%")
        if disk_io > 70:
            bottlenecks.append(f"High disk I/O: {disk_io}%")
        if network_io > 75:
            bottlenecks.append(f"High network utilization: {network_io}%")
        
        return bottlenecks
    
    def calculate_capacity_recommendation(self, current_capacity: int,
                                        utilization: float,
                                        growth_rate: float = 0.1) -> int:
        """Calculate recommended capacity"""
        if utilization < 50:
            return max(current_capacity - 1, 1)  # Can scale down
        elif utilization > 70:
            recommended = int(current_capacity * (1 + growth_rate))
            return max(recommended, current_capacity + 1)  # Ensure at least +1
        return current_capacity  # Optimal
    
    def generate_report(self, metrics: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive performance report"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'summary': {},
            'bottlenecks': [],
            'recommendations': [],
            'capacity_planning': {}
        }
        
        # Response time analysis
        if 'response_times' in metrics:
            report['summary']['response_time'] = self.analyze_response_time(metrics['response_times'])
        
        # Bottleneck detection
        if all(k in metrics for k in ['cpu_util', 'memory_util']):
            bottlenecks = self.detect_bottlenecks(
                metrics.get('cpu_util', 0),
                metrics.get('memory_util', 0),
                metrics.get('disk_io', 0),
                metrics.get('network_io', 0)
            )
            report['bottlenecks'] = bottlenecks
            
            if bottlenecks:
                report['recommendations'].append("Address identified bottlenecks")
        
        # Capacity recommendations
        if 'current_capacity' in metrics and 'utilization' in metrics:
            recommended = self.calculate_capacity_recommendation(
                metrics['current_capacity'],
                metrics['utilization']
            )
            report['capacity_planning'] = {
                'current_capacity': metrics['current_capacity'],
                'current_utilization': metrics['utilization'],
                'recommended_capacity': recommended,
                'action': 'scale_up' if recommended > metrics['current_capacity'] else 'scale_down' if recommended < metrics['current_capacity'] else 'maintain'
            }
        
        logger.info(f"Performance report generated: {len(report['recommendations'])} recommendations")
        return report
    
    def compare_performance(self, baseline: Dict[str, Any],
                           current: Dict[str, Any]) -> Dict[str, Any]:
        """Compare current performance against baseline"""
        comparison = {
            'timestamp': datetime.now().isoformat(),
            'metrics': {}
        }
        
        for key in baseline.keys():
            if key in current:
                baseline_val = baseline[key]
                current_val = current[key]
                
                if isinstance(baseline_val, (int, float)):
                    change = current_val - baseline_val
                    pct_change = (change / baseline_val * 100) if baseline_val != 0 else 0
                    
                    comparison['metrics'][key] = {
                        'baseline': baseline_val,
                        'current': current_val,
                        'change': change,
                        'pct_change': pct_change,
                        'status': 'improved' if change < 0 else 'degraded' if change > 0 else 'same'
                    }
        
        return comparison
