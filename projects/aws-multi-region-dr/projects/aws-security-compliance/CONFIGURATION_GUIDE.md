# Configuration Guide

## Environment Configuration

### AWS Credentials
```bash
# Option 1: AWS CLI Configuration
aws configure

# Option 2: Environment Variables
export AWS_ACCESS_KEY_ID="your-access-key"
export AWS_SECRET_ACCESS_KEY="your-secret-key"
export AWS_DEFAULT_REGION="us-east-1"

# Option 3: IAM Role (EC2/Lambda)
# Automatically uses attached role credentials
```

### Python Configuration

#### Logging
```python
import logging

# Set log level
logging.basicConfig(level=logging.DEBUG)

# Or per module
logger = logging.getLogger('python.security_hub')
logger.setLevel(logging.INFO)
```

#### Region Configuration
```python
from python.security_hub import SecurityHubManager

# Specify region
manager = SecurityHubManager(region_name="eu-west-1")
```

## Service Configuration

### Security Hub Configuration
```python
manager = SecurityHubManager()

# Enable with custom tags
manager.enable_security_hub(
    enable_default_standards=True,
    tags={
        "Environment": "production",
        "Team": "security"
    }
)

# Enable specific standards
standards = [
    "arn:aws:securityhub:us-east-1::standards/aws-foundational-security-best-practices/v/1.0.0",
    "arn:aws:securityhub:us-east-1::standards/pci-dss/v/3.2.1"
]
manager.enable_standards(standards)
```

### GuardDuty Configuration
```python
detector = ThreatDetector()

# Enable detector
detector_id = detector.enable_guardduty()

# Check status
status = detector.get_detector_status()
```

### Config Manager Configuration
```python
config = ConfigManager()

# Enable Config
config.enable_config()

# Add compliance rules
config.put_config_rule(
    "s3-bucket-public-read-prohibited",
    "S3_BUCKET_PUBLIC_READ_PROHIBITED"
)
```

### Secrets Manager Configuration
```python
secrets = SecretsManager()

# Create secret
secrets.create_secret(
    "prod/database/password",
    "my-secure-password",
    description="Production database password"
)

# Configure rotation
secrets.rotate_secret(
    "prod/database/password",
    rotation_days=30
)
```

### Network Security Configuration
```python
network = ZeroTrustNetwork()

# Create security group for database tier
db_sg = network.create_security_group(
    "database-sg",
    "Database tier security group",
    "vpc-12345678"
)

# Allow only from application tier
network.add_security_group_rule(
    db_sg["GroupId"],
    "tcp",
    5432,
    cidr="10.0.2.0/24"  # App tier CIDR
)
```

### Incident Configuration
```python
incidents = IncidentManager()

# Create incident with specific details
incident_id = incidents.create_incident(
    "Security Breach Detected",
    "Unauthorized API access from suspicious IP",
    IncidentSeverity.CRITICAL,
    "i-1234567890abcdef0"
)

# Execute playbook
incidents.execute_playbook("breach-response", incident_id)
```

## Compliance Rules Configuration

### Common Compliance Rules

#### Security Hub Standards
```
CIS AWS Foundations Benchmark v1.2.0
PCI DSS v3.2.1
SOC 2 Type II
AWS Foundational Security Best Practices
```

#### Config Rules
```
S3 Bucket Versioning
Encrypted Volumes
Public Access Block
Root Account MFA
VPC Flow Logs
CloudTrail Enabled
```

## Performance Tuning

### Pagination
```python
# Large result sets use pagination automatically
findings = manager.get_security_findings(days_back=90)
# Handles 100+ findings automatically
```

### Filtering
```python
# Specific filtering to reduce data
high_severity = manager.get_security_findings(
    severity=["CRITICAL", "HIGH"]
)
```

### Regional Considerations
```python
# Multi-region deployment
regions = ["us-east-1", "eu-west-1", "ap-southeast-1"]
managers = [SecurityHubManager(r) for r in regions]
```

## Security Best Practices

### IAM Permissions
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "securityhub:*",
                "guardduty:*",
                "config:*",
                "secretsmanager:*",
                "ec2:Describe*"
            ],
            "Resource": "*"
        }
    ]
}
```

### Secret Storage
```python
# Use AWS Secrets Manager, not environment variables
secret = manager.get_secret("prod/api-key")
# Never print or log secrets
```

### Audit Logging
```python
# All operations are logged
# Configure CloudWatch for central logging
logging.basicConfig(
    level=logging.INFO,
    handlers=[...CloudWatch handler...]
)
```

## Configuration Files

### YAML Configuration (Future)
```yaml
security_hub:
  enabled: true
  standards:
    - cis-benchmark
    - pci-dss

guardduty:
  enabled: true
  finding_frequency: FIFTEEN_MINUTES

config:
  enabled: true
  rules:
    - s3-versioning
    - encrypted-volumes
```

## Environment-Specific Configuration

### Development
```python
# Less strict, more verbose logging
logging.basicConfig(level=logging.DEBUG)
manager = SecurityHubManager(region_name="us-east-1")
```

### Production
```python
# Strict compliance, minimal logging
logging.basicConfig(level=logging.WARNING)
manager = SecurityHubManager(region_name="us-east-1")
# Enable all standards and strict controls
```

### Testing
```python
# Mocked AWS services
from moto import mock_securityhub
with mock_securityhub():
    manager = SecurityHubManager()
```

## Troubleshooting Configuration

### Missing Credentials
```
Error: Unable to locate credentials
Solution: Configure AWS credentials or IAM role
```

### Permission Denied
```
Error: User is not authorized to perform action
Solution: Update IAM permissions
```

### Invalid Region
```
Error: Invalid region name
Solution: Use valid AWS region
```

## Configuration Validation

```python
def validate_configuration():
    try:
        manager = SecurityHubManager()
        manager.enable_security_hub()
        return True
    except Exception as e:
        print(f"Configuration error: {e}")
        return False
```
