"""
Input validators for Cost Governance Platform
"""

import re
from typing import Optional
from ..constants import REGEX_EMAIL, REGEX_AWS_ACCOUNT_ID, REGEX_AWS_ARN
from ..exceptions import ValidationError


def validate_email(email: str) -> bool:
    """
    Validate email address
    
    Args:
        email: Email address to validate
    
    Returns:
        True if valid, raises ValidationError otherwise
    """
    if not isinstance(email, str):
        raise ValidationError("Email must be a string")
    
    if not re.match(REGEX_EMAIL, email):
        raise ValidationError(f"Invalid email address: {email}")
    
    return True


def validate_budget_amount(amount: float) -> bool:
    """
    Validate budget amount
    
    Args:
        amount: Budget amount to validate
    
    Returns:
        True if valid, raises ValidationError otherwise
    """
    if not isinstance(amount, (int, float)):
        raise ValidationError("Budget amount must be a number")
    
    if amount < 0:
        raise ValidationError("Budget amount cannot be negative")
    
    if amount == 0:
        raise ValidationError("Budget amount must be greater than zero")
    
    return True


def validate_region(region: str) -> bool:
    """
    Validate AWS region
    
    Args:
        region: AWS region to validate
    
    Returns:
        True if valid, raises ValidationError otherwise
    """
    valid_regions = [
        "us-east-1", "us-east-2", "us-west-1", "us-west-2",
        "eu-west-1", "eu-central-1", "ap-southeast-1", "ap-northeast-1"
    ]
    
    if region not in valid_regions:
        raise ValidationError(f"Invalid AWS region: {region}")
    
    return True


def validate_account_id(account_id: str) -> bool:
    """
    Validate AWS account ID
    
    Args:
        account_id: Account ID to validate
    
    Returns:
        True if valid, raises ValidationError otherwise
    """
    if not re.match(REGEX_AWS_ACCOUNT_ID, account_id):
        raise ValidationError(f"Invalid AWS account ID: {account_id}")
    
    return True


def validate_arn(arn: str) -> bool:
    """
    Validate AWS ARN
    
    Args:
        arn: ARN to validate
    
    Returns:
        True if valid, raises ValidationError otherwise
    """
    if not re.match(REGEX_AWS_ARN, arn, re.IGNORECASE):
        raise ValidationError(f"Invalid AWS ARN: {arn}")
    
    return True


def validate_time_period(start_date: str, end_date: str) -> bool:
    """
    Validate time period
    
    Args:
        start_date: Start date (YYYY-MM-DD)
        end_date: End date (YYYY-MM-DD)
    
    Returns:
        True if valid, raises ValidationError otherwise
    """
    from datetime import datetime
    
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        
        if start > end:
            raise ValidationError("Start date must be before end date")
        
        return True
    except ValueError as e:
        raise ValidationError(f"Invalid date format: {str(e)}")


def validate_threshold(threshold: float, threshold_type: str = "percentage") -> bool:
    """
    Validate threshold value
    
    Args:
        threshold: Threshold value
        threshold_type: Type of threshold (percentage or absolute)
    
    Returns:
        True if valid, raises ValidationError otherwise
    """
    if not isinstance(threshold, (int, float)):
        raise ValidationError("Threshold must be a number")
    
    if threshold_type == "percentage":
        if threshold < 0 or threshold > 100:
            raise ValidationError("Percentage threshold must be between 0 and 100")
    elif threshold_type == "absolute":
        if threshold < 0:
            raise ValidationError("Absolute threshold cannot be negative")
    
    return True
