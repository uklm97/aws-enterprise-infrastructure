# AWS Cost Governance - Deployment Guide

## Overview

This guide provides step-by-step instructions for deploying the AWS Cost Governance Platform to your AWS account.

## Prerequisites

- AWS Account with appropriate permissions
- AWS CLI v2+ configured
- Terraform >= 1.0
- Python 3.8+
- Git

## Pre-Deployment Steps

### 1. Set Up AWS Credentials

```bash
aws configure
# Or set environment variables:
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_REGION=us-east-1
```

### 2. Clone Repository

```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-cost-governance-prod
```

### 3. Set Up Python Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 4. Configure Environment Variables

```bash
cp terraform/terraform.tfvars.example terraform/terraform.tfvars
# Edit terraform/terraform.tfvars with your values
```

## Local Testing

Before deploying to AWS, run tests locally:

```bash
# Run unit tests
pytest python/tests/unit/ -v

# Run all tests
make test

# Check code quality
make lint
```

## Terraform Deployment

### 1. Initialize Terraform

```bash
cd terraform
terraform init
```

### 2. Validate Configuration

```bash
terraform validate
terraform plan -out=tfplan
```

### 3. Apply Configuration

```bash
terraform apply tfplan
```

### 4. Verify Deployment

```bash
# Check outputs
terraform output

# Verify resources
aws budgets describe-budgets --account-id $(aws sts get-caller-identity --query Account --output text)
aws sns list-topics
aws cloudwatch describe-dashboards
```

## Deployment Checklist

- [ ] AWS credentials configured
- [ ] Environment variables set
- [ ] Unit tests passing
- [ ] Terraform plan reviewed
- [ ] Email addresses configured for alerts
- [ ] SNS subscriptions confirmed
- [ ] CloudWatch dashboard accessible
- [ ] Budget alerts tested

## Post-Deployment Steps

1. **Confirm SNS Subscriptions**
   - Check email inbox for SNS confirmation
   - Click link to confirm subscription

2. **Verify Alert Channels**
   - Create test budget
   - Trigger alert to verify notifications working

3. **Configure Cost Allocation Tags**
   - Enable required tags in Cost Explorer
   - Tag existing resources

4. **Set Up Additional Integrations**
   - Configure automation workflows
   - Set up custom dashboards
   - Configure reporting

## Troubleshooting

### Terraform State Issues

```bash
# Check state
terraform state list

# Refresh state
terraform refresh

# Fix state conflicts
terraform state mv <source> <destination>
```

### Permission Issues

```bash
# Check IAM user permissions
aws iam get-user-policy --user-name <user> --policy-name <policy>

# Test Cost Explorer access
aws ce get-cost-and-usage --time-period Start=2024-01-01,End=2024-01-31
```

### SNS Subscription Issues

```bash
# List subscriptions
aws sns list-subscriptions-by-topic --topic-arn <arn>

# Resend confirmation
aws sns confirm-subscription \
  --topic-arn <arn> \
  --token <token-from-email>
```

## Scaling Considerations

- **Multi-Account**: Use AWS Organizations for cost aggregation
- **High Volume**: Enable Cost and Usage Reports for detailed analysis
- **Performance**: Adjust Lambda memory and timeout settings
- **Storage**: Configure S3 lifecycle policies for cost reports

## Security Best Practices

1. **IAM Roles**: Use least privilege principle
2. **Encryption**: Enable KMS encryption for S3 buckets
3. **Logging**: Enable CloudTrail for audit logging
4. **Network**: Use VPC endpoints for private connectivity
5. **Secrets**: Store sensitive data in AWS Secrets Manager

## Monitoring Deployment

```bash
# Check Lambda logs
aws logs tail /aws/lambda/cost-optimization --follow

# Monitor CloudWatch alarms
aws cloudwatch describe-alarms

# Check EventBridge rules
aws events list-rules

# View cost data
aws ce get-cost-and-usage \
  --time-period Start=2024-01-01,End=2024-01-31 \
  --granularity MONTHLY \
  --metrics BlendedCost
```

## Rollback Procedure

```bash
# View previous state
terraform state list

# Rollback to previous version
terraform destroy

# Or keep resources and just remove state
terraform state rm <resource>
```

## Support

For deployment issues:
- Check CloudWatch Logs
- Review Terraform error messages
- Verify IAM permissions
- Check AWS service limits
- Contact AWS support if needed
