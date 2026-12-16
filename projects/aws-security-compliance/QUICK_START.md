# Quick Start Guide - AWS Security & Compliance Framework

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- AWS CLI configured with appropriate credentials (optional for testing)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Verify Installation
```bash
python -c "from python.security_hub import SecurityHubManager; print('✓ SecurityHubManager imported successfully')"
```

## 📚 Basic Usage Examples

### Security Hub Manager
```python
from python.security_hub import SecurityHubManager

# Initialize
manager = SecurityHubManager(region_name="us-east-1")

# Enable Security Hub
manager.enable_security_hub()

# Get security findings
findings = manager.get_security_findings(severity=["HIGH", "CRITICAL"])

# Calculate security score
score = manager.get_security_score()
print(f"Security Score: {score['security_score']}/100")
```

### GuardDuty Threat Detector
```python
from python.guardduty import ThreatDetector

# Initialize
detector = ThreatDetector(region_name="us-east-1")

# Enable GuardDuty
detector_id = detector.enable_guardduty()

# Get threat findings
findings = detector.get_threat_findings(severity=7.0)

# Respond to threats
for finding in findings:
    detector.respond_to_threat(finding)
```

### AWS Config Manager
```python
from python.config import ConfigManager

# Initialize
manager = ConfigManager(region_name="us-east-1")

# Enable Config
manager.enable_config()

# Get compliance summary
summary = manager.get_compliance_summary()
print(f"Compliance: {summary['compliance_percentage']}%")
```

### Secrets Manager
```python
from python.secrets import SecretsManager

# Initialize
manager = SecretsManager(region_name="us-east-1")

# Create secret
manager.create_secret("my-secret", "secret-value")

# Get secret
value = manager.get_secret("my-secret")

# List all secrets
secrets = manager.list_secrets()
```

### Zero-Trust Network
```python
from python.network_security import ZeroTrustNetwork

# Initialize
network = ZeroTrustNetwork(region_name="us-east-1")

# Create security group
sg = network.create_security_group("test-sg", "Test security group", "vpc-123")

# Add ingress rule
network.add_security_group_rule(sg["GroupId"], "tcp", 443)
```

### Incident Manager
```python
from python.incident_response import IncidentManager, IncidentSeverity

# Initialize
manager = IncidentManager()

# Create incident
incident_id = manager.create_incident(
    "Security Breach Detected",
    "Unauthorized access attempt",
    IncidentSeverity.CRITICAL,
    "i-1234567890abcdef0"
)

# Update status
manager.update_incident_status(incident_id, "RESOLVED")

# Get active incidents
active = manager.list_active_incidents()
```

### Compliance Reporter
```python
from python.reporting import ComplianceReporter

# Initialize
reporter = ComplianceReporter()

# Generate report
compliance_data = {
    "check_1": {"status": "PASS"},
    "check_2": {"status": "FAIL"}
}

report = reporter.generate_compliance_report(compliance_data)

# Generate executive summary
summary = reporter.generate_executive_summary(report)
print(f"Compliance: {summary['compliance_percentage']}%")
print(f"Risk Level: {summary['risk_level']}")
```

## 🧪 Running Tests

### Run All Tests
```bash
pytest tests/ -v
```

### Run Tests with Coverage
```bash
pytest tests/ --cov=python --cov-report=html
```

### Run Specific Test File
```bash
pytest tests/test_modules.py -v
```

## 📋 Configuration

### Environment Variables
```bash
export AWS_REGION=us-east-1
export AWS_PROFILE=default
```

### Logging Configuration
```python
import logging
logging.basicConfig(level=logging.INFO)
```

## ✅ Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Requirements installed (`pip install -r requirements.txt`)
- [ ] All modules importable
- [ ] Tests passing (`pytest tests/ -v`)
- [ ] Security Hub Manager initialized
- [ ] GuardDuty Detector initialized
- [ ] Config Manager initialized
- [ ] All managers return proper responses

## 🆘 Troubleshooting

### ImportError: No module named 'boto3'
```bash
pip install boto3
```

### Tests fail with AWS errors
Tests use moto for mocking AWS services. Ensure moto is installed:
```bash
pip install moto
```

### Module not found errors
Ensure you're running from the project root directory:
```bash
cd aws-security-compliance
```

## 📖 Next Steps

1. Read [LOCAL_TESTING_GUIDE.md](LOCAL_TESTING_GUIDE.md) for detailed testing
2. Review [API_REFERENCE.md](API_REFERENCE.md) for all available methods
3. Check [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) for AWS deployment
4. See [ARCHITECTURE.md](ARCHITECTURE.md) for system design

## 🔗 Resources

- [AWS Security Hub](https://aws.amazon.com/securityhub/)
- [AWS GuardDuty](https://aws.amazon.com/guardduty/)
- [AWS Config](https://aws.amazon.com/config/)
- [AWS Secrets Manager](https://aws.amazon.com/secrets-manager/)
