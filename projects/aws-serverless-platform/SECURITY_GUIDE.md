# Security Guide

Security best practices for AWS Serverless Platform.

## Overview

This platform implements multiple layers of security:
- Encryption at rest and in transit
- Identity and access management
- Network isolation
- Audit and logging
- Data protection

## Encryption

### At Rest

All data stored in AWS services is encrypted:

```hcl
# KMS Encryption
- DynamoDB: KMS customer-managed key
- SQS: KMS encryption enabled
- SNS: KMS encryption enabled
- S3: Server-side encryption
- EBS (optional): KMS encrypted volumes
```

Enable in terraform.tfvars:

```hcl
enable_encryption = true
kms_key_deletion_window = 7  # days
```

### In Transit

- API Gateway: HTTPS/TLS 1.2+
- VPC Endpoints: Encrypted communication
- Lambda: Secure inter-service communication

## Identity & Access

### IAM Roles

Least privilege principle applied:

**Lambda Execution Role:**
```json
{
  "Effect": "Allow",
  "Action": [
    "dynamodb:PutItem",
    "dynamodb:GetItem",
    "sqs:SendMessage",
    "sns:Publish",
    "logs:*"
  ],
  "Resource": "arn:aws:..."
}
```

**Step Functions Role:**
```json
{
  "Effect": "Allow",
  "Action": [
    "lambda:InvokeFunction",
    "sqs:SendMessage",
    "sns:Publish"
  ],
  "Resource": "arn:aws:..."
}
```

### API Keys

Optional API key authentication:

```bash
# Create API key
aws apigateway create-api-key \
  --name serverless-platform-key \
  --enabled

# Use in requests
curl -H "X-API-Key: your-key" https://api/orders
```

### VPC Support (Optional)

Run Lambda in VPC for network isolation:

```hcl
# terraform/terraform.tfvars
vpc_id = "vpc-12345678"
vpc_subnet_ids = ["subnet-123", "subnet-456"]
```

## Audit & Logging

### CloudTrail

Enable for all API calls:

```bash
aws cloudtrail create-trail \
  --name serverless-platform-trail \
  --s3-bucket-name audit-logs

aws cloudtrail start-logging \
  --trail-name serverless-platform-trail
```

### CloudWatch Logs

Logs retention configured:

```hcl
log_retention_days = 30  # Adjust as needed
```

View logs:

```bash
aws logs tail /aws/lambda/function-name --follow
```

### X-Ray Tracing

Distributed tracing enabled:

```hcl
enable_xray_tracing = true
```

## Secrets Management

### Best Practices

**DO:**
- Use AWS Secrets Manager for sensitive data
- Rotate credentials regularly
- Use IAM roles, not static credentials
- Enable MFA for AWS console access

**DON'T:**
- Store secrets in code
- Commit credentials to Git
- Use root AWS account
- Share API keys

### Example: Store Database Password

```python
import boto3

secrets = boto3.client('secretsmanager')
secret = secrets.get_secret_value(
    SecretId='serverless-platform/db-password'
)
password = secret['SecretString']
```

## Network Security

### API Gateway

- Regional endpoint (no public IP exposure)
- Optional VPC endpoint for private access
- DDoS protection via AWS Shield

### Lambda VPC Configuration

```hcl
vpc_config {
  subnet_ids         = ["subnet-123"]
  security_group_ids = ["sg-123"]
}
```

Security group rules:

```hcl
resource "aws_security_group" "lambda" {
  name = "lambda-sg"
  
  egress {
    from_port   = 0
    to_port     = 65535
    protocol    = "tcp"
    cidr_blocks = ["10.0.0.0/8"]  # VPC only
  }
}
```

## Data Protection

### DynamoDB

- **Point-in-Time Recovery**: Enabled
- **Backups**: Automatic + manual
- **Encryption**: KMS
- **Streams**: Monitor data changes

### SQS/SNS

- **Encryption**: KMS
- **Dead Letter Queue**: Protects failed messages
- **Message Retention**: 14 days

## Compliance

### Standards

Supports compliance with:
- **HIPAA**: With proper configuration
- **PCI DSS**: Encryption + access controls
- **SOC 2**: Audit logging + monitoring
- **GDPR**: Data retention policies

### Configuration

```hcl
# terraform/terraform.tfvars
compliance_requirements = ["HIPAA", "PCI"]
data_classification = "confidential"
```

## Incident Response

### Monitoring

Alert on suspicious activity:

```bash
# High error rate
aws cloudwatch put-metric-alarm \
  --alarm-name lambda-errors \
  --metric-name Errors \
  --threshold 10 \
  --comparison-operator GreaterThanThreshold
```

### Response Plan

1. **Detect**: CloudWatch alarms trigger
2. **Assess**: Check logs and metrics
3. **Respond**: Auto-healing or manual intervention
4. **Review**: Post-incident analysis

## Security Checklist

- [ ] Enable encryption for all services
- [ ] Configure IAM roles with least privilege
- [ ] Enable CloudTrail logging
- [ ] Set up CloudWatch alarms
- [ ] Configure VPC (if needed)
- [ ] Enable X-Ray tracing
- [ ] Regular security reviews
- [ ] Automated backups configured
- [ ] Secrets in Secrets Manager
- [ ] API authentication enabled

---

**See Also**: [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
