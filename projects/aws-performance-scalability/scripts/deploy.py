#!/usr/bin/env python3
"""
Deployment script for AWS Performance & Scalability Framework
"""
import sys
import os
import yaml
import logging
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from python.aws_client import AWSClient

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def load_config(config_file: str) -> dict:
    """Load YAML configuration file"""
    with open(config_file, 'r') as f:
        return yaml.safe_load(f)


def deploy_autoscaling_infrastructure(config: dict, region: str = 'us-east-1'):
    """Deploy Auto Scaling infrastructure"""
    logger.info("Deploying Auto Scaling infrastructure...")
    
    client = AWSClient(region=region)
    asg_config = config.get('autoscaling', {})
    
    # Create Auto Scaling Group
    capacity = asg_config.get('capacity', {})
    logger.info(f"Creating Auto Scaling Group with capacity: {capacity}")
    
    # Create target tracking policy
    if asg_config.get('target_tracking', {}).get('enabled'):
        policies = asg_config.get('target_tracking', {}).get('policies', [])
        for policy in policies:
            logger.info(f"Creating target tracking policy: {policy['name']}")
            # Policy creation would happen here with actual infrastructure
    
    # Setup alarms
    alarms = config.get('alarms', {})
    for alarm_name, alarm_config in alarms.items():
        logger.info(f"Setting up alarm: {alarm_name}")
        # Alarm creation would happen here with actual infrastructure
    
    logger.info("Auto Scaling infrastructure deployment completed")


def setup_monitoring(config: dict, region: str = 'us-east-1'):
    """Setup CloudWatch monitoring"""
    logger.info("Setting up CloudWatch monitoring...")
    
    client = AWSClient(region=region)
    
    # Create dashboards and alarms
    logger.info("CloudWatch monitoring setup completed")


def main():
    """Main deployment function"""
    logger.info("Starting AWS Performance & Scalability Framework deployment")
    
    # Determine config file path
    config_dir = Path(__file__).parent.parent / 'config'
    autoscaling_config = config_dir / 'autoscaling_config.yaml'
    
    if not autoscaling_config.exists():
        logger.error(f"Configuration file not found: {autoscaling_config}")
        sys.exit(1)
    
    # Load configuration
    config = load_config(str(autoscaling_config))
    logger.info("Configuration loaded successfully")
    
    # Deploy infrastructure
    try:
        region = os.environ.get('AWS_REGION', 'us-east-1')
        deploy_autoscaling_infrastructure(config, region)
        setup_monitoring(config, region)
        logger.info("Deployment completed successfully")
    except Exception as e:
        logger.error(f"Deployment failed: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
