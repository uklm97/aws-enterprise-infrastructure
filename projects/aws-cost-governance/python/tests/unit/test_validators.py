"""Unit tests for validators"""

import pytest
from python.utils.validators import (
    validate_email,
    validate_budget_amount,
    validate_region,
    validate_account_id,
    validate_time_period
)
from python.exceptions import ValidationError


@pytest.mark.unit
class TestValidators:
    """Test suite for input validators"""
    
    def test_validate_email_valid(self):
        """Test valid email validation"""
        assert validate_email("test@example.com") is True
        assert validate_email("user.name+tag@example.co.uk") is True
    
    def test_validate_email_invalid(self):
        """Test invalid email validation"""
        with pytest.raises(ValidationError):
            validate_email("invalid-email")
        
        with pytest.raises(ValidationError):
            validate_email("@example.com")
    
    def test_validate_email_non_string(self):
        """Test non-string email validation"""
        with pytest.raises(ValidationError):
            validate_email(123)
    
    def test_validate_budget_amount_valid(self):
        """Test valid budget amount"""
        assert validate_budget_amount(1000.0) is True
        assert validate_budget_amount(1) is True
        assert validate_budget_amount(0.01) is True
    
    def test_validate_budget_amount_invalid(self):
        """Test invalid budget amounts"""
        with pytest.raises(ValidationError):
            validate_budget_amount(-100.0)
        
        with pytest.raises(ValidationError):
            validate_budget_amount(0)
    
    def test_validate_budget_amount_non_numeric(self):
        """Test non-numeric budget amount"""
        with pytest.raises(ValidationError):
            validate_budget_amount("1000")
    
    def test_validate_region_valid(self):
        """Test valid regions"""
        assert validate_region("us-east-1") is True
        assert validate_region("eu-west-1") is True
    
    def test_validate_region_invalid(self):
        """Test invalid region"""
        with pytest.raises(ValidationError):
            validate_region("invalid-region")
    
    def test_validate_account_id_valid(self):
        """Test valid account ID"""
        assert validate_account_id("123456789012") is True
    
    def test_validate_account_id_invalid(self):
        """Test invalid account ID"""
        with pytest.raises(ValidationError):
            validate_account_id("12345")
        
        with pytest.raises(ValidationError):
            validate_account_id("abcdefghijkl")
    
    def test_validate_time_period_valid(self):
        """Test valid time period"""
        assert validate_time_period("2024-01-01", "2024-01-31") is True
    
    def test_validate_time_period_invalid_dates(self):
        """Test invalid time period"""
        with pytest.raises(ValidationError):
            validate_time_period("2024-01-31", "2024-01-01")
    
    def test_validate_time_period_invalid_format(self):
        """Test invalid date format"""
        with pytest.raises(ValidationError):
            validate_time_period("01-01-2024", "31-01-2024")
