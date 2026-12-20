#!/usr/bin/env python3
"""Generate all implementation files for AWS Operations Automation"""

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent

# AWS Client Module
AWS_CLIENT = '''"""AWS Client Management Module"""
import boto3, logging
from typing import Dict, List, Optional, Any
from botocore.exceptions import ClientError
from datetime import datetime

class AWSClient:
    def __init__(self, region="us-east-1", logger=None):
        self.region = region
        self.logger = logger or logging.getLogger(__name__)
        self._clients = {}
    
    def _get_client(self, service):
        if service not in self._clients:
            self._clients[service] = boto3.client(service, region_name=self.region)
        return self._clients[service]
    
    def get_instances(self, filters=None):
        try:
            ec2 = self._get_client('ec2')
            response = ec2.describe_instances(**({"Filters": filters} if filters else {}))
            instances = []
            for r in response.get('Reservations', []):
                instances.extend(r.get('Instances', []))
            self.logger.info(f"Retrieved {len(instances)} instances")
            return instances
        except Exception as e:
            self.logger.error(f"Failed to get instances: {e}")
            raise
    
    def start_instances(self, instance_ids):
        if not instance_ids: return False
        try:
            self._get_client('ec2').start_instances(InstanceIds=instance_ids)
            self.logger.info(f"Started instances: {instance_ids}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to start: {e}")
            raise
    
    def stop_instances(self, instance_ids):
        if not instance_ids: return False
        try:
            self._get_client('ec2').stop_instances(InstanceIds=instance_ids)
            self.logger.info(f"Stopped instances: {instance_ids}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to stop: {e}")
            raise
'''

# Logger Module
LOGGER_MODULE = '''"""Logging Module"""
import logging
import sys
from pathlib import Path

class Logger:
    @staticmethod
    def setup(name, level=logging.INFO):
        logger = logging.getLogger(name)
        logger.setLevel(level)
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        if not logger.handlers:
            logger.addHandler(handler)
        return logger
'''

# Config Manager
CONFIG_MANAGER = '''"""Configuration Management"""
import yaml
from pathlib import Path
from typing import Dict, Any

class ConfigManager:
    def __init__(self, config_file):
        self.config_file = Path(config_file)
        self.config = self.load()
    
    def load(self) -> Dict[str, Any]:
        if self.config_file.exists():
            with open(self.config_file) as f:
                return yaml.safe_load(f) or {}
        return {}
    
    def get(self, key, default=None):
        keys = key.split('.')
        value = self.config
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default
        return value if value is not None else default
    
    def save(self):
        self.config_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.config_file, 'w') as f:
            yaml.dump(self.config, f)
'''

# Scheduler
SCHEDULER_MODULE = '''"""Task Scheduler"""
import schedule
import time
import logging

class Scheduler:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def schedule_daily(self, time_str, job_func, *args):
        schedule.every().day.at(time_str).do(job_func, *args)
        self.logger.info(f"Scheduled daily job at {time_str}")
    
    def schedule_hourly(self, job_func, *args):
        schedule.every().hour.do(job_func, *args)
        self.logger.info("Scheduled hourly job")
    
    def run(self):
        self.logger.info("Scheduler running...")
        while True:
            schedule.run_pending()
            time.sleep(60)
'''

FILES_TO_CREATE = {
    "python/core/aws_client.py": AWS_CLIENT,
    "python/core/logger.py": LOGGER_MODULE,
    "python/core/config_manager.py": CONFIG_MANAGER,
    "python/core/scheduler.py": SCHEDULER_MODULE,
}

def create_files():
    """Create all implementation files"""
    for file_path, content in FILES_TO_CREATE.items():
        full_path = PROJECT_ROOT / file_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        with open(full_path, 'w') as f:
            f.write(content)
        print(f"✓ Created {file_path}")

if __name__ == "__main__":
    create_files()
    print("\n✅ All core modules created!")
