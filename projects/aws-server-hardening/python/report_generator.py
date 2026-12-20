"""
Report generator for hardening audits
"""

import json
from datetime import datetime
from typing import Dict, Any, List


class ReportGenerator:
    """Generate hardening reports in various formats"""
    
    def __init__(self, report_name: str):
        self.report_name = report_name
        self.timestamp = datetime.now()
        self.data = {
            'name': report_name,
            'timestamp': self.timestamp.isoformat(),
            'checks': [],
            'vulnerabilities': [],
            'summary': {}
        }
    
    def add_check(self, check_name: str, status: str, details: str = ""):
        """Add a security check result"""
        self.data['checks'].append({
            'name': check_name,
            'status': status,
            'details': details,
            'timestamp': datetime.now().isoformat()
        })
    
    def add_vulnerability(self, vuln_name: str, severity: str, details: str):
        """Add a vulnerability finding"""
        self.data['vulnerabilities'].append({
            'name': vuln_name,
            'severity': severity,
            'details': details,
            'timestamp': datetime.now().isoformat()
        })
    
    def calculate_summary(self):
        """Calculate report summary"""
        checks = self.data['checks']
        vulns = self.data['vulnerabilities']
        
        passed_checks = len([c for c in checks if c['status'] == 'PASS'])
        failed_checks = len([c for c in checks if c['status'] == 'FAIL'])
        
        critical_vulns = len([v for v in vulns if v['severity'] == 'CRITICAL'])
        high_vulns = len([v for v in vulns if v['severity'] == 'HIGH'])
        medium_vulns = len([v for v in vulns if v['severity'] == 'MEDIUM'])
        low_vulns = len([v for v in vulns if v['severity'] == 'LOW'])
        
        self.data['summary'] = {
            'total_checks': len(checks),
            'passed_checks': passed_checks,
            'failed_checks': failed_checks,
            'pass_rate': (passed_checks / len(checks) * 100) if checks else 0,
            'total_vulnerabilities': len(vulns),
            'critical': critical_vulns,
            'high': high_vulns,
            'medium': medium_vulns,
            'low': low_vulns
        }
    
    def to_json(self, filepath: str):
        """Export report to JSON"""
        self.calculate_summary()
        with open(filepath, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def to_text(self, filepath: str):
        """Export report to text format"""
        self.calculate_summary()
        with open(filepath, 'w') as f:
            f.write(f"{'='*80}\n")
            f.write(f"Security Hardening Report: {self.data['name']}\n")
            f.write(f"Generated: {self.data['timestamp']}\n")
            f.write(f"{'='*80}\n\n")
            
            f.write("SUMMARY\n")
            f.write(f"{'-'*80}\n")
            summary = self.data['summary']
            f.write(f"Total Checks: {summary.get('total_checks', 0)}\n")
            f.write(f"Passed: {summary.get('passed_checks', 0)}\n")
            f.write(f"Failed: {summary.get('failed_checks', 0)}\n")
            f.write(f"Pass Rate: {summary.get('pass_rate', 0):.2f}%\n\n")
            
            f.write(f"Total Vulnerabilities: {summary.get('total_vulnerabilities', 0)}\n")
            f.write(f"  - Critical: {summary.get('critical', 0)}\n")
            f.write(f"  - High: {summary.get('high', 0)}\n")
            f.write(f"  - Medium: {summary.get('medium', 0)}\n")
            f.write(f"  - Low: {summary.get('low', 0)}\n\n")
            
            if self.data['vulnerabilities']:
                f.write("VULNERABILITIES\n")
                f.write(f"{'-'*80}\n")
                for vuln in self.data['vulnerabilities']:
                    f.write(f"[{vuln['severity']}] {vuln['name']}\n")
                    f.write(f"  Details: {vuln['details']}\n\n")
            
            failed = [c for c in self.data['checks'] if c['status'] == 'FAIL']
            if failed:
                f.write("FAILED CHECKS\n")
                f.write(f"{'-'*80}\n")
                for check in failed:
                    f.write(f"[FAIL] {check['name']}\n")
                    f.write(f"  Details: {check['details']}\n\n")
