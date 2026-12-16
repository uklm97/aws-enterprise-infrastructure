#!/usr/bin/env python3
"""
Unit tests for the AWS Audit Framework

Run tests with: pytest tests/ -v
"""

import pytest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from audit_framework import AWSAuditFramework
from utils.config import ConfigManager
from utils.report_generator import ReportGenerator


class TestConfigManager:
    """Test configuration loading"""
    
    def test_config_loads_yaml(self):
        """Test that configuration loads from YAML"""
        config_mgr = ConfigManager('config/audit_config.yaml')
        config = config_mgr.load_config()
        
        assert config is not None
        assert 'aws_region' in config
        assert 'audit_modules' in config
    
    def test_config_has_defaults(self):
        """Test that configuration has default values"""
        config_mgr = ConfigManager('nonexistent.yaml')
        config = config_mgr.load_config()
        
        assert config['aws_region'] == 'us-east-1'
        assert config['audit_modules']['security'] is True
        assert config['reporting']['output_dir'] == 'reports'
    
    def test_config_merges_defaults(self):
        """Test that loaded config merges with defaults"""
        config_mgr = ConfigManager('config/audit_config.yaml')
        config = config_mgr.load_config()
        
        # Should have both custom and default values
        assert 'aws_region' in config
        assert 'reporting' in config
        assert config['reporting']['output_dir'] is not None


class TestAWSAuditFramework:
    """Test the main audit framework"""
    
    def test_framework_initialization(self):
        """Test that framework initializes correctly"""
        framework = AWSAuditFramework('config/audit_config.yaml')
        
        assert framework is not None
        assert framework.config is not None
        assert framework.logger is not None
    
    def test_framework_validates_config(self):
        """Test that framework validates required config keys"""
        framework = AWSAuditFramework('config/audit_config.yaml')
        
        # Should have required configuration
        assert 'aws_region' in framework.config
        assert 'audit_modules' in framework.config
        assert 'reporting' in framework.config
    
    def test_framework_summary_generation(self):
        """Test audit summary generation"""
        framework = AWSAuditFramework('config/audit_config.yaml')
        
        # Create mock findings
        framework.reports = {
            'security': {
                'findings': [
                    {'severity': 'critical'},
                    {'severity': 'high'},
                    {'severity': 'medium'},
                ],
                'total_issues': 3
            }
        }
        
        summary = framework._generate_summary()
        
        assert summary['total_findings'] == 3
        assert summary['critical_findings'] == 1
        assert summary['high_findings'] == 1
        assert summary['medium_findings'] == 1


class TestReportGenerator:
    """Test report generation"""
    
    def test_report_generator_initialization(self):
        """Test that report generator initializes"""
        config = {
            'reporting': {
                'output_dir': 'reports',
                'templates_dir': None
            }
        }
        generator = ReportGenerator(config)
        
        assert generator is not None
        assert generator.output_dir.exists()
    
    def test_json_report_generation(self):
        """Test JSON report generation"""
        config = {
            'reporting': {
                'output_dir': 'reports',
                'templates_dir': None
            }
        }
        generator = ReportGenerator(config)
        
        reports = {
            'security': {'findings': []},
            'summary': {'total_findings': 0}
        }
        
        json_path = generator.generate_json_report(reports)
        assert json_path.exists()


class TestAuditModules:
    """Test individual audit modules"""
    
    def test_security_audit_initialization(self):
        """Test security auditor initialization"""
        from security_audit import SecurityAuditor
        
        config = {'aws_region': 'us-east-1'}
        clients = {
            'iam': None,
            'ec2': None,
            's3': None,
            'rds': None,
            'kms': None,
            'cloudtrail': None,
            'guardduty': None,
            'securityhub': None,
        }
        
        auditor = SecurityAuditor(clients, config)
        assert auditor is not None
        assert auditor.config == config
    
    def test_cost_auditor_initialization(self):
        """Test cost auditor initialization"""
        from cost_audit import CostAuditor
        
        config = {'aws_region': 'us-east-1'}
        clients = {'ce': None}
        
        auditor = CostAuditor(clients, config)
        assert auditor is not None
        
        # Should run without error
        result = auditor.run_audit()
        assert 'timestamp' in result
        assert 'summary' in result


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
