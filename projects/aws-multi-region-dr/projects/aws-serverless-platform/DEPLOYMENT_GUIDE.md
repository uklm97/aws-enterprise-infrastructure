# Deployment Guide

Production deployment of AWS Serverless Platform.

## Prerequisites

- AWS Account with admin access
- AWS CLI, Terraform >=1.0, Python 3.8+
- Terraform state backend (S3 + DynamoDB)
- Email for notifications

## Deployment Steps

### 1. Clone & Setup

```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd projects/aws-serverless-platform

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Backend

Create `terraform/backend.tf`:

```hcl
terraform {
  backend "s3" {
    bucket         = "your-state-bucket"
    key            = "serverless-platform/terraform.tfstate"
    region         = "us-east-1"
    encrypt        = true
    dynamodb_table = "terraform-lock"
  }
}
```

### 3. Create Variables

Create `terraform/terraform.tfvars`:

```hcl
aws_region           = "us-east-1"
environment          = "prod"
project_name         = "aws-serverless-platform"
notification_email   = "admin@company.com"
alert_email          = "alerts@company.com"
enable_encryption    = true
enable_xray_tracing  = true
log_retention_days   = 30
```

### 4. Plan & Deploy

```bash
cd terraform
terraform init
terraform plan -out=tfplan
terraform apply tfplan
```

### 5. Post-Deployment

```bash
# Confirm SNS email subscriptions
# Check email and confirm subscription links

# Test API
API_URL=$(terraform output -raw api_gateway_url)
curl -X GET $API_URL/health

# Verify resources
terraform output
```

## Upgrading

```bash
# Update code/variables
terraform plan
terraform apply

# Update Lambda functions
zip -r lambda.zip python/lambda/
aws lambda update-function-code \
  --function-name function-name \
  --zip-file fileb://lambda.zip
```

## Rollback

```bash
# Keep state file, revert code to previous commit
git checkout previous-commit
cd terraform
terraform plan
terraform apply
```

## Disaster Recovery

```bash
# DynamoDB backup
aws dynamodb create-backup \
  --table-name table-name \
  --backup-name backup-$(date +%Y%m%d)

# Export state
terraform state pull > backup.tfstate
```

## Monitoring

```bash
# View alarms
aws cloudwatch describe-alarms

# Check Lambda metrics
aws cloudwatch get-metric-statistics \
  --namespace AWS/Lambda \
  --metric-name Errors

# Monitor costs
aws ce list-cost-anomalies --time-period START,END
```

---

**See Also**: [QUICK_START.md](QUICK_START.md), [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
