"""
AWS Container & Kubernetes Platform - Python Package

Provides comprehensive automation for AWS container orchestration including:
- EKS cluster management
- Kubernetes resource orchestration
- ECR container registry operations
- Prometheus monitoring setup
"""

__version__ = "1.0.0"
__author__ = "AWS Platform Team"
__license__ = "MIT"

from .eks_management import EKSClusterManager
from .container_orchestration import KubernetesManager
from .container_registry import ECRManager
from .monitoring import PrometheusManager

__all__ = [
    'EKSClusterManager',
    'KubernetesManager',
    'ECRManager',
    'PrometheusManager',
]
