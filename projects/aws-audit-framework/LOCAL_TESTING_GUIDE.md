# Local Testing Guide for AWS Audit Framework

## 🧪 Testing Without AWS Account

This guide explains how to test the audit framework locally without AWS credentials.

## ✨ Features of Local Testing

- ✅ **No AWS Account Required** - Run with synthetic data
- ✅ **Fast Execution** - Instant results without API calls
- ✅ **Full Test Coverage** - Test all audit modules
- ✅ **Realistic Data** - Generated data mimics real AWS resources
- ✅ **Report Generation** - Creates actual reports for verification
- ✅ **Configuration Testing** - Validate config files locally

## 🚀 Running Tests

### **1. Install Test Dependencies**

```bash
cd python
pip install -r requirements.txt

# Optional: Install test/dev dependencies
pip install pytest pytest-cov pytest-mock mock
```

### **2. Run All Tests**

```bash
# Using pytest
pytest tests/ -v

# View coverage report
pytest tests/ --cov=. --cov-report=html
```

### **3. Run Specific Test Module**

```bash
# Test security audit module
pytest tests/test_security_audit.py -v

# Test cost audit module
pytest tests/test_cost_audit.py -v
```

### **4. Run Mock Audit (Synthetic Data)**

```bash
# Generate and audit synthetic AWS environment
python audit_framework.py --mock-mode --comprehensive

# Generate specific report format
python audit_framework.py --mock-mode --security --output-format html
```

## 📊 Test Data Generation

The framework generates realistic test data:

### **Security Audit Test Data**
- 5-10 IAM users with varying configurations
- 3-5 security groups with different rules
- 2-3 VPCs with network configurations
- S3, EBS, RDS, KMS encryption status

### **Cost Audit Test Data**
- Monthly cost estimates ($500-$5000)
- Service-wise cost breakdown
- Resource utilization metrics

### **Performance Audit Test Data**
- CPU/Memory metrics over time
- Network performance data
- Disk I/O statistics

### **Compliance Audit Test Data**
- CIS benchmark scores (0-100)
- Config rule compliance status
- Security Hub findings count

## 🧩 Unit Testing Examples

### **Test Security Audit Module**

```python
# tests/test_security_audit.py
import pytest
from security_audit import SecurityAuditor

def test_iam_analysis_with_mock_data():
    """Test IAM analysis with synthetic data"""
    mock_clients = {
        'iam': MockIAMClient(),
        'ec2': MockEC2Client(),
        's3': MockS3Client(),
    }
    config = {'aws_region': 'us-east-1'}
    
    auditor = SecurityAuditor(mock_clients, config)
    result = auditor.run_audit()
    
    assert result['timestamp'] is not None
    assert 'iam_analysis' in result
```
