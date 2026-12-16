"""
AWS Cost Governance Platform

A comprehensive cost governance platform for AWS with advanced budget management,
cost optimization, monitoring, and automation capabilities.
"""

__version__ = "2.0.0"
__author__ = "AWS Cost Governance Team"
__license__ = "MIT"

from .config import Config
from .logger import setup_logger

# Initialize logger
logger = setup_logger(__name__)

__all__ = ["Config", "setup_logger", "logger"]
