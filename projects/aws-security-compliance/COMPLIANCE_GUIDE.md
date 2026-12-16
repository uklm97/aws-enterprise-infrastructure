# Compliance Guide

## Supported Standards

### CIS AWS Foundations Benchmark
- Controls for security best practices
- Automated checking via Config
- Scoring and reporting

### PCI DSS Compliance
- Payment card data protection
- Access controls
- Encryption requirements
- Audit logging

### SOC 2 Type II
- Security controls
- Availability requirements
- Processing integrity
- Confidentiality protections

### HIPAA Compliance
- Protected health information (PHI) protection
- Encryption requirements
- Access controls
- Audit logging
- Breach notification

## Compliance Monitoring

### Using Config Manager
```python
config = ConfigManager()
summary = config.get_compliance_summary()

print(f"Compliance %: {summary['compliance_percentage']}")
print(f"Compliant Rules: {summary['compliant_rules']}")
print(f"Non-Compliant Rules: {summary['non_compliant_rules']}")
```

### Generate Compliance Reports
```python
reporter = ComplianceReporter()
data = {
    "s3_versioning": {"status": "PASS"},
    "encrypted_ebs": {"status": "PASS"},
    "public_access_block": {"status": "FAIL"}
}

report = reporter.generate_compliance_report(data)
summary = reporter.generate_executive_summary(report)

print(f"Compliance %: {summary['compliance_percentage']}")
print(f"Risk Level: {summary['risk_level']}")
```

## Common Compliance Checks

### S3 Security
- Bucket versioning enabled
- Server-side encryption enabled
- Block public access enabled
- Access logging enabled
- MFA delete enabled

### EC2 Security
- EBS encryption enabled
- Security groups restrict access
- Security group ingress rules
- VPC Flow Logs enabled
- Instance monitoring enabled

### Database Security
- Encryption at rest enabled
- Encryption in transit enabled
- Backup retention enabled
- Multi-AZ enabled
- Enhanced monitoring enabled

### IAM Security
- Root account MFA enabled
- MFA enforced for all users
- Password policies enforced
- Access key rotation
- Unused credentials removed

### Logging & Auditing
- CloudTrail enabled
- VPC Flow Logs enabled
- Config enabled
- CloudWatch Logs enabled
- Log retention configured

## Compliance Workflow

```python
from python.config import ConfigManager
from python.reporting import ComplianceReporter

# 1. Enable compliance monitoring
config = ConfigManager()
config.enable_config()

# 2. Enable compliance rules
rules = [
    "s3-bucket-versioning-enabled",
    "encrypted-volumes",
    "public-access-block-enabled"
]
for rule in rules:
    config.put_config_rule(rule, rule.upper())

# 3. Monitor compliance
summary = config.get_compliance_summary()

# 4. Generate reports
reporter = ComplianceReporter()
report = reporter.generate_compliance_report(summary)

# 5. Export for audit
reporter.export_report_json(report, "compliance_report.json")
```

## Remediation

### Automated Remediation
```python
# Non-compliant resources identified
non_compliant = config.get_non_compliant_resources()

for resource in non_compliant:
    # Trigger remediation workflow
    # Update configuration
    # Re-evaluate compliance
    pass
```

### Manual Remediation
1. Review non-compliant resources
2. Understand compliance requirements
3. Plan changes
4. Test in non-prod
5. Apply to production
6. Verify compliance

## Audit Trail

```python
# All compliance activities logged
# Review CloudTrail for:
# - Resource changes
# - Config rule modifications
# - Compliance score changes
# - Report generation

logs_client = boto3.client('logs')
# Query logs for compliance events
```

## Compliance Metrics

| Metric | Target | Threshold |
|--------|--------|-----------|
| Compliance % | ≥95% | PASS |
| Mean Time to Remediate | <24 hrs | PASS |
| Audit Log Completeness | 100% | PASS |
| Configuration Drift | 0% | PASS |

## Reporting

### Monthly Report
```python
# Generate monthly compliance report
reporter = ComplianceReporter()
report = reporter.generate_compliance_report(monthly_data)
reporter.export_report_json(report, f"compliance_{month}.json")
```

### Executive Summary
```python
summary = reporter.generate_executive_summary(report)
# Includes:
# - Compliance percentage
# - Risk level
# - Recommendations
# - Trend analysis
```

### Trend Analysis
```python
historical_reports = [jan_report, feb_report, mar_report]
trend = reporter.calculate_compliance_trend(historical_reports)
print(f"Compliance trending: {trend['trend']}")
```

## Best Practices

1. **Automate Compliance Checks** - Continuous monitoring
2. **Document Exceptions** - Maintain exception register
3. **Regular Audits** - Quarterly compliance reviews
4. **Training** - Team compliance awareness
5. **Testing** - Validate compliance controls
6. **Evidence Collection** - Maintain audit evidence
7. **Remediation** - Quick issue resolution

## Compliance Roadmap

**Q1:** CIS Benchmark Implementation
**Q2:** PCI DSS Validation
**Q3:** SOC 2 Audit Preparation
**Q4:** HIPAA Assessment

## Resources

- CIS Benchmarks: https://www.cisecurity.org/
- PCI DSS: https://www.pcisecuritystandards.org/
- SOC 2: https://www.aicpa.org/soc2
- HIPAA: https://www.hhs.gov/hipaa/

## Contact

- Compliance Team: compliance@company.com
- Audit: audit@company.com
- Security: security@company.com
