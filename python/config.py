"""
Configuration management for AWS Cost Governance Platform
"""

import os
from pathlib import Path
from typing import Optional, Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Configuration management for the platform"""
    
    # AWS Configuration
    AWS_REGION: str = os.getenv("AWS_REGION", "us-east-1")
    AWS_PROFILE: str = os.getenv("AWS_PROFILE", "default")
    AWS_ACCOUNT_ID: Optional[str] = os.getenv("AWS_ACCOUNT_ID")
    
    # Project Configuration
    PROJECT_NAME: str = os.getenv("PROJECT_NAME", "aws-cost-governance")
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "dev")
    
    # Logging Configuration
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FORMAT: str = os.getenv("LOG_FORMAT", "json")
    LOG_FILE: Optional[str] = os.getenv("LOG_FILE")
    
    # Budget Configuration
    MONTHLY_BUDGET_LIMIT: float = float(os.getenv("MONTHLY_BUDGET_LIMIT", "5000"))
    DAILY_BUDGET_LIMIT: float = float(os.getenv("DAILY_BUDGET_LIMIT", "200"))
    EC2_BUDGET_LIMIT: float = float(os.getenv("EC2_BUDGET_LIMIT", "2000"))
    RDS_BUDGET_LIMIT: float = float(os.getenv("RDS_BUDGET_LIMIT", "1000"))
    
    # Alert Configuration
    ALERT_EMAIL: str = os.getenv("ALERT_EMAIL", "")
    BUDGET_EMAIL: str = os.getenv("BUDGET_EMAIL", "")
    REPORT_EMAIL: str = os.getenv("REPORT_EMAIL", "")
    
    # Feature Flags
    ENABLE_ANOMALY_DETECTION: bool = os.getenv("ENABLE_ANOMALY_DETECTION", "true").lower() == "true"
    ENABLE_RIGHTSIZING: bool = os.getenv("ENABLE_RIGHTSIZING", "true").lower() == "true"
    ENABLE_RESERVED_INSTANCES: bool = os.getenv("ENABLE_RESERVED_INSTANCES", "true").lower() == "true"
    ENABLE_SAVINGS_PLANS: bool = os.getenv("ENABLE_SAVINGS_PLANS", "true").lower() == "true"
    ENABLE_AUTO_REMEDIATION: bool = os.getenv("ENABLE_AUTO_REMEDIATION", "false").lower() == "true"
    
    # Optimization Thresholds
    OPTIMIZATION_THRESHOLD: float = float(os.getenv("OPTIMIZATION_THRESHOLD", "0.7"))
    ANOMALY_THRESHOLD: float = float(os.getenv("ANOMALY_THRESHOLD", "0.2"))
    
    # Reporting
    REPORT_FREQUENCY: str = os.getenv("REPORT_FREQUENCY", "daily")  # daily, weekly, monthly
    REPORT_S3_BUCKET: str = os.getenv("REPORT_S3_BUCKET", "")
    REPORT_S3_PREFIX: str = os.getenv("REPORT_S3_PREFIX", "cost-reports/")
    
    # API Configuration
    API_TIMEOUT: int = int(os.getenv("API_TIMEOUT", "30"))
    API_MAX_RETRIES: int = int(os.getenv("API_MAX_RETRIES", "3"))
    API_RETRY_BACKOFF: int = int(os.getenv("API_RETRY_BACKOFF", "2"))
    
    # Data Configuration
    COST_DATA_RETENTION_DAYS: int = int(os.getenv("COST_DATA_RETENTION_DAYS", "90"))
    HISTORICAL_DAYS: int = int(os.getenv("HISTORICAL_DAYS", "30"))
    
    @classmethod
    def to_dict(cls) -> Dict[str, Any]:
        """Convert configuration to dictionary"""
        return {
            key: getattr(cls, key)
            for key in dir(cls)
            if not key.startswith("_") and key.isupper()
        }
    
    @classmethod
    def validate(cls) -> bool:
        """Validate configuration"""
        required_fields = ["AWS_REGION", "PROJECT_NAME", "ENVIRONMENT"]
        
        for field in required_fields:
            if not getattr(cls, field):
                raise ValueError(f"Required configuration '{field}' is not set")
        
        # Validate email configuration
        if cls.ENVIRONMENT == "prod":
            if not cls.ALERT_EMAIL or not cls.BUDGET_EMAIL:
                raise ValueError(
                    "In production environment, ALERT_EMAIL and BUDGET_EMAIL must be configured"
                )
        
        return True
