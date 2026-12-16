"""Unit tests for AWS Security modules"""
import pytest
from unittest.mock import patch, MagicMock
import sys
sys.path.insert(0, '.')

from python.security_hub.security_hub_manager import SecurityHubManager
from python.guardduty.threat_detector import ThreatDetector
from python.config.config_manager import ConfigManager
from python.secrets.secrets_manager import SecretsManager
from python.incident_response.incident_manager import IncidentManager, IncidentSeverity
from python.reporting.compliance_reporter import ComplianceReporter


@patch('boto3.client')
class TestSecurityHubManager:
    def test_init(self, mock_client):
        m = SecurityHubManager()
        assert m.region_name == "us-east-1"
    
    def test_enable_success(self, mock_client):
        m = SecurityHubManager()
        result = m.enable_security_hub()
        assert isinstance(result, bool)
    
    def test_get_findings(self, mock_client):
        mock_shub = MagicMock()
        mock_paginator = MagicMock()
        mock_paginator.paginate.return_value = [{"Findings": [{"Id": "1"}]}]
        mock_shub.get_paginator.return_value = mock_paginator
        mock_client.return_value = mock_shub
        
        m = SecurityHubManager()
        findings = m.get_security_findings()
        assert isinstance(findings, list)


@patch('boto3.client')
class TestThreatDetector:
    def test_init(self, mock_client):
        d = ThreatDetector()
        assert d.region_name == "us-east-1"
    
    def test_enable_guardduty(self, mock_client):
        mock_gd = MagicMock()
        mock_gd.create_detector.return_value = {"DetectorId": "det-123"}
        mock_client.return_value = mock_gd
        
        d = ThreatDetector()
        result = d.enable_guardduty()
        assert result == "det-123"


@patch('boto3.client')
class TestConfigManager:
    def test_init(self, mock_client):
        m = ConfigManager()
        assert m.region_name == "us-east-1"
    
    def test_enable_config(self, mock_client):
        m = ConfigManager()
        result = m.enable_config()
        assert isinstance(result, bool)


@patch('boto3.client')
class TestSecretsManager:
    def test_init(self, mock_client):
        m = SecretsManager()
        assert m.region_name == "us-east-1"
    
    def test_create_secret(self, mock_client):
        m = SecretsManager()
        result = m.create_secret("test", "value")
        assert isinstance(result, bool)


class TestIncidentManager:
    def test_create_incident(self):
        m = IncidentManager()
        inc_id = m.create_incident("Test", "Desc", IncidentSeverity.HIGH, "res")
        assert inc_id in m.incidents
    
    def test_update_status(self):
        m = IncidentManager()
        inc_id = m.create_incident("T", "D", IncidentSeverity.HIGH, "res")
        result = m.update_incident_status(inc_id, "RESOLVED")
        assert result is True
    
    def test_list_active(self):
        m = IncidentManager()
        m.create_incident("T1", "D", IncidentSeverity.HIGH, "res")
        active = m.list_active_incidents()
        assert len(active) == 1


class TestComplianceReporter:
    def test_generate_report(self):
        r = ComplianceReporter()
        data = {"c1": {"status": "PASS"}, "c2": {"status": "FAIL"}}
        report = r.generate_compliance_report(data)
        assert "report_id" in report
        assert report["summary"]["total_checks"] == 2
    
    def test_risk_levels(self):
        r = ComplianceReporter()
        low = r.generate_executive_summary(
            {"report_id": "t", "summary": {"total_checks": 100, "passed_checks": 96}})
        medium = r.generate_executive_summary(
            {"report_id": "t", "summary": {"total_checks": 100, "passed_checks": 85}})
        high = r.generate_executive_summary(
            {"report_id": "t", "summary": {"total_checks": 100, "passed_checks": 70}})
        
        assert low["risk_level"] == "LOW"
        assert medium["risk_level"] == "MEDIUM"
        assert high["risk_level"] == "HIGH"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
