# AWS Landing Zone - Quick Start Guide

## ⚡ 5-Minute Quick Start

### Prerequisites
- AWS CLI v2 installed (`aws --version`)
- AWS credentials configured (`aws configure`)
- Terraform v1.0+ (for Terraform deployment)
- Bash shell (Linux/Mac or WSL on Windows)
- jq installed (for JSON processing)

### Option 1: Terraform (Recommended for IaC)
```bash
cd projects/aws-landing-zone/custom

# Review variables
cat variables.tf

# Initialize Terraform
terraform init

# Preview changes
terraform plan

# Deploy
terraform apply

# Verify deployment
terraform output -json
```

### Option 2: CloudFormation (Recommended for AWS-native)
```bash
cd projects/aws-landing-zone/cloudformation

# Review template
aws cloudformation validate-template --template-body file://main.json

# Deploy
./deploy-landing-zone.sh -c

# Monitor progress
aws cloudformation describe-stack-events --stack-name aws-landing-zone
```

### Option 3: AWS Control Tower
```bash
cd projects/aws-landing-zone/automation

# Deploy Control Tower
./deploy-control-tower.sh

# Monitor deployment (this takes 30-60 minutes)
aws controltower list-landing-zones
```

---

## 🎯 Key Components Created

### 1. **AWS Organizations**
- Multi-account structure with OUs (Organizational Units)
- Security, Infrastructure, Workloads, and Sandbox OUs
- Centralized billing and policy management

### 2. **Identity & Access**
- AWS SSO (Single Sign-On) with 3 permission sets:
  - Administrator (Full access)
  - Developer (PowerUser access)
  - ReadOnly (Read-only access)

### 3. **Security & Compliance**
- AWS CloudTrail (Multi-region audit logging)
- AWS Config (Configuration management)
- S3 buckets for logs (Encrypted, versioned, public access blocked)
- Service Control Policies (Deny root access, require MFA)

### 4. **Monitoring & Alerting**
- CloudWatch Dashboards (Executive & Security)
- SNS Topics (Landing Zone, Security, Compliance alerts)
- Budget Alerts (80% and 100% thresholds)
- CloudWatch Log Groups (30-day retention)

---

## 📊 Variables & Configuration

### Critical Variables (Terraform)
```hcl
aws_region          = "us-east-1"
admin_email         = "admin@example.com"
project_name        = "aws-landing-zone"
organization_name   = "My Organization"
budget_amount       = "1000"
log_retention_days  = "30"
```

### Critical Parameters (CloudFormation)
See `cloudformation/parameters.json` or deploy script for full list.

---

## ✅ Post-Deployment Checklist

After deployment completes:

- [ ] Verify Organizations structure
- [ ] Check OUs created
- [ ] Verify SSO
- [ ] Check CloudTrail
- [ ] Verify Config
- [ ] Review dashboards in CloudWatch console
- [ ] Verify SNS topics
- [ ] Check budgets
- [ ] Review S3 buckets for logs

---

## 🚀 Next Steps

1. Configure SSO Users
2. Create child accounts using create-account.sh
3. Enable GuardDuty and Security Hub
4. Configure custom policies
5. Set up compliance monitoring

---

## ⚠️ Important Notes

- **First-time setup**: 15-30 minutes (Terraform/CF), 30-60 minutes (Control Tower)
- **Costs**: Minimal (CloudTrail ~$0.10 per 100K events)
- **Permissions**: Requires admin access to management account
- **Multi-region**: By default, multi-region for high availability

---

**Next**: See [LOCAL_TESTING_GUIDE.md](LOCAL_TESTING_GUIDE.md) for testing without AWS.
