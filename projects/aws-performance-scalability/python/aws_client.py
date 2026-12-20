"""
AWS Client Module - Handles all AWS service interactions
"""
import boto3
from botocore.exceptions import ClientError
from typing import Dict, List, Any, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AWSClient:
    """Main AWS client for interacting with AWS services"""
    
    def __init__(self, region: str = 'us-east-1'):
        """Initialize AWS Client"""
        self.region = region
        self.autoscaling = boto3.client('autoscaling', region_name=region)
        self.ec2 = boto3.client('ec2', region_name=region)
        self.cloudwatch = boto3.client('cloudwatch', region_name=region)
        self.elbv2 = boto3.client('elbv2', region_name=region)
        self.logs = boto3.client('logs', region_name=region)
        
    def create_auto_scaling_group(self, asg_name: str, launch_config: str,
                                 min_size: int, max_size: int,
                                 desired_capacity: int,
                                 availability_zones: List[str]) -> bool:
        """Create Auto Scaling Group"""
        try:
            self.autoscaling.create_auto_scaling_group(
                AutoScalingGroupName=asg_name,
                LaunchConfigurationName=launch_config,
                MinSize=min_size,
                MaxSize=max_size,
                DesiredCapacity=desired_capacity,
                AvailabilityZones=availability_zones
            )
            logger.info(f"ASG '{asg_name}' created")
            return True
        except ClientError as e:
            logger.error(f"Error creating ASG: {str(e)}")
            return False
    
    def create_scaling_policy(self, asg_name: str, policy_name: str,
                             policy_type: str, target_value: float = None,
                             metric_name: str = None) -> Optional[str]:
        """Create Auto Scaling Policy"""
        try:
            response = self.autoscaling.put_scaling_policy(
                AutoScalingGroupName=asg_name,
                PolicyName=policy_name,
                PolicyType=policy_type or 'TargetTrackingScaling',
                TargetTrackingConfiguration={
                    'TargetValue': target_value or 70.0,
                    'PredefinedMetricSpecification': {
                        'PredefinedMetricType': metric_name or 'ASGAverageCPUUtilization'
                    }
                } if policy_type != 'StepScaling' else None
            )
            logger.info(f"Scaling policy '{policy_name}' created")
            return response.get('PolicyARN')
        except ClientError as e:
            logger.error(f"Error creating policy: {str(e)}")
            return None
    
    def put_metric_alarm(self, alarm_name: str, metric_name: str,
                        namespace: str, statistic: str, period: int,
                        evaluation_periods: int, threshold: float,
                        comparison_operator: str) -> bool:
        """Create CloudWatch Alarm"""
        try:
            self.cloudwatch.put_metric_alarm(
                AlarmName=alarm_name,
                MetricName=metric_name,
                Namespace=namespace,
                Statistic=statistic,
                Period=period,
                EvaluationPeriods=evaluation_periods,
                Threshold=threshold,
                ComparisonOperator=comparison_operator
            )
            logger.info(f"Alarm '{alarm_name}' created")
            return True
        except ClientError as e:
            logger.error(f"Error creating alarm: {str(e)}")
            return False
    
    def get_asg_metrics(self, asg_name: str, metric_name: str,
                       hours: int = 1) -> List[Dict[str, Any]]:
        """Get ASG metrics from CloudWatch"""
        try:
            from datetime import datetime, timedelta
            end_time = datetime.utcnow()
            start_time = end_time - timedelta(hours=hours)
            
            response = self.cloudwatch.get_metric_statistics(
                Namespace='AWS/EC2',
                MetricName=metric_name,
                Dimensions=[{'Name': 'AutoScalingGroupName', 'Value': asg_name}],
                StartTime=start_time,
                EndTime=end_time,
                Period=300,
                Statistics=['Average', 'Maximum']
            )
            return response.get('Datapoints', [])
        except ClientError as e:
            logger.error(f"Error retrieving metrics: {str(e)}")
            return []
    
    def describe_asg(self, asg_name: str) -> Optional[Dict[str, Any]]:
        """Describe Auto Scaling Group"""
        try:
            response = self.autoscaling.describe_auto_scaling_groups(
                AutoScalingGroupNames=[asg_name]
            )
            return response['AutoScalingGroups'][0] if response['AutoScalingGroups'] else None
        except ClientError as e:
            logger.error(f"Error describing ASG: {str(e)}")
            return None
    
    def list_all_asgs(self) -> List[Dict[str, Any]]:
        """List all Auto Scaling Groups"""
        try:
            asgs = []
            paginator = self.autoscaling.get_paginator('describe_auto_scaling_groups')
            for page in paginator.paginate():
                asgs.extend(page['AutoScalingGroups'])
            return asgs
        except ClientError as e:
            logger.error(f"Error listing ASGs: {str(e)}")
            return []
