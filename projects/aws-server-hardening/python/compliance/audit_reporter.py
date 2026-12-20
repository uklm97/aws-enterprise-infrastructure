"""Audit Report Generator"""
import json
from datetime import datetime

class AuditReporter:
    def __init__(self, audit_name: str):
        self.audit_name = audit_name
        self.timestamp = datetime.now()
        self.audit_data = {
            'audit_name': audit_name,
            'timestamp': self.timestamp.isoformat(),
            'vulnerabilities': [],
            'recommendations': [],
        }
    
    def add_vulnerability(self, vuln_id: str, title: str, severity: str):
        self.audit_data['vulnerabilities'].append({
            'id': vuln_id,
            'title': title,
            'severity': severity,
        })
    
    def add_recommendation(self, priority: str, recommendation: str):
        self.audit_data['recommendations'].append({
            'priority': priority,
            'recommendation': recommendation,
        })
    
    def export_to_json(self, filepath: str):
        with open(filepath, 'w') as f:
            json.dump(self.audit_data, f, indent=2)
