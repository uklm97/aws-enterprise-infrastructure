"""
Custom exceptions for AWS Cost Governance Platform
"""

from typing import Optional, Dict, Any


class CostGovernanceException(Exception):
    """Base exception for Cost Governance Platform"""
    
    def __init__(
        self,
        message: str,
        error_code: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.error_code = error_code
        self.details = details or {}
        super().__init__(self.message)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert exception to dictionary"""
        return {
            "error": self.__class__.__name__,
            "message": self.message,
            "error_code": self.error_code,
            "details": self.details
        }


class AWSAPIError(CostGovernanceException):
    """Raised when AWS API call fails"""
    pass


class ConfigurationError(CostGovernanceException):
    """Raised when configuration is invalid"""
    pass


class ValidationError(CostGovernanceException):
    """Raised when input validation fails"""
    pass


class ResourceNotFoundError(CostGovernanceException):
    """Raised when a resource is not found"""
    pass


class InsufficientPermissionsError(CostGovernanceException):
    """Raised when IAM permissions are insufficient"""
    pass


class TimeoutError(CostGovernanceException):
    """Raised when operation times out"""
    pass


class DataIntegrityError(CostGovernanceException):
    """Raised when data integrity check fails"""
    pass


class BudgetError(CostGovernanceException):
    """Raised when budget operation fails"""
    pass


class OptimizationError(CostGovernanceException):
    """Raised when optimization operation fails"""
    pass


class MonitoringError(CostGovernanceException):
    """Raised when monitoring operation fails"""
    pass


class AutomationError(CostGovernanceException):
    """Raised when automation operation fails"""
    pass


class ReportGenerationError(CostGovernanceException):
    """Raised when report generation fails"""
    pass


class NotificationError(CostGovernanceException):
    """Raised when notification fails"""
    pass


class StateError(CostGovernanceException):
    """Raised when object is in invalid state"""
    pass
