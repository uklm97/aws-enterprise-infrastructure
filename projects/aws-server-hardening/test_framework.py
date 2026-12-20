#!/usr/bin/env python3
"""Test AWS Server Hardening Framework"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / 'python'))

from logger import Logger
from report_generator import ReportGenerator
from linux_hardening.security_config import SecurityConfig
from windows_hardening.security_policy import SecurityPolicy

logger = Logger(__name__)

def test_linux_hardening():
    """Test Linux hardening"""
    logger.info("\n=== Testing Linux Hardening ===")
    sec_config = SecurityConfig()
    kernel_params = sec_config.harden_kernel_parameters()
    logger.success(f"✓ Kernel params: {len(kernel_params)} configured")
    return True

def test_windows_hardening():
    """Test Windows hardening"""
    logger.info("\n=== Testing Windows Hardening ===")
    sec_policy = SecurityPolicy()
    password_policy = sec_policy.configure_password_policy()
    logger.success(f"✓ Password policy: Min length {password_policy['min_length']}")
    return True

def test_report_generation():
    """Test report generation"""
    logger.info("\n=== Testing Report Generation ===")
    report = ReportGenerator("Test Report")
    report.add_check("Test Check", "PASS", "All good")
    logger.success("✓ Report generated")
    return True

if __name__ == "__main__":
    try:
        logger.info("\nAWS Server Hardening Framework Test Suite\n")
        test_linux_hardening()
        test_windows_hardening()
        test_report_generation()
        logger.success("\n✓ All tests passed!\n")
    except Exception as e:
        logger.error(f"\n✗ Test failed: {e}\n")
        sys.exit(1)
