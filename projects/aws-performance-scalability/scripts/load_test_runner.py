#!/usr/bin/env python3
"""
Load Testing Runner - Execute load tests from configuration
"""
import sys
import os
import json
import yaml
import logging
from pathlib import Path
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from python.load_tester import LoadTester
from python.performance_analyzer import PerformanceAnalyzer

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def load_config(config_file: str) -> dict:
    """Load YAML configuration file"""
    with open(config_file, 'r') as f:
        return yaml.safe_load(f)


def run_load_test_scenario(scenario_name: str, scenario_config: dict,
                          endpoint: str) -> dict:
    """Run a specific load test scenario"""
    logger.info(f"Running scenario: {scenario_name}")
    logger.info(f"Description: {scenario_config.get('description', 'N/A')}")
    
    tester = LoadTester(endpoint=endpoint)
    
    if scenario_config.get('method') == 'stress':
        # Stress test
        results = tester.run_stress_test(
            max_requests=scenario_config.get('max_requests', 100),
            increment=scenario_config.get('increment', 10),
            path=scenario_config.get('path', '/')
        )
    else:
        # Regular load test
        result = tester.run_load_test(
            num_requests=scenario_config.get('num_requests', 100),
            num_threads=scenario_config.get('num_threads', 10),
            path=scenario_config.get('path', '/'),
            method=scenario_config.get('method', 'GET')
        )
        results = [result]
    
    return {
        'scenario_name': scenario_name,
        'timestamp': datetime.now().isoformat(),
        'results': results
    }


def save_results(test_results: list, output_file: str):
    """Save test results to file"""
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_file, 'w') as f:
        json.dump(test_results, f, indent=2, default=str)
    
    logger.info(f"Results saved to: {output_file}")


def print_summary(test_results: list):
    """Print summary of test results"""
    print("\n" + "="*60)
    print("LOAD TEST RESULTS SUMMARY")
    print("="*60)
    
    for test in test_results:
        print(f"\nScenario: {test['scenario_name']}")
        print(f"Timestamp: {test['timestamp']}")
        
        for i, result in enumerate(test['results']):
            print(f"\n  Test Run {i+1}:")
            print(f"    Total Requests: {result.get('total_requests', 'N/A')}")
            print(f"    Successful: {result.get('successful_requests', 'N/A')}")
            print(f"    Failed: {result.get('failed_requests', 'N/A')}")
            print(f"    Success Rate: {result.get('success_rate', 'N/A'):.2f}%")
            print(f"    Throughput: {result.get('throughput', 'N/A'):.2f} req/s")
            print(f"    Avg Response Time: {result.get('avg_response_time', 'N/A'):.3f}s")
            print(f"    P95 Response Time: {result.get('p95_response_time', 'N/A'):.3f}s")
            print(f"    P99 Response Time: {result.get('p99_response_time', 'N/A'):.3f}s")
    
    print("\n" + "="*60)


def main():
    """Main load testing runner"""
    logger.info("Starting Load Test Runner")
    
    config_file = Path(__file__).parent.parent / 'config' / 'load_testing_config.yaml'
    
    if not config_file.exists():
        logger.error(f"Configuration file not found: {config_file}")
        sys.exit(1)
    
    config = load_config(str(config_file))
    endpoint = config.get('general', {}).get('endpoint')
    
    if not endpoint:
        logger.error("Endpoint not configured in load_testing_config.yaml")
        sys.exit(1)
    
    # Run all scenarios
    all_results = []
    scenarios = config.get('scenarios', {})
    
    if not scenarios:
        logger.error("No test scenarios defined")
        sys.exit(1)
    
    for scenario_name, scenario_config in scenarios.items():
        try:
            result = run_load_test_scenario(scenario_name, scenario_config, endpoint)
            all_results.append(result)
        except Exception as e:
            logger.error(f"Error running scenario {scenario_name}: {str(e)}")
    
    # Save and print results
    output_dir = config.get('reporting', {}).get('output_directory', './load_test_reports')
    output_file = os.path.join(
        output_dir,
        f"load_test_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    )
    
    save_results(all_results, output_file)
    print_summary(all_results)
    
    logger.info("Load testing completed")


if __name__ == '__main__':
    main()
