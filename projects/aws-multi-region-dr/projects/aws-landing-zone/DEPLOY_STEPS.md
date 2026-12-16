# AWS Landing Zone - Deployment Steps

## 🚀 Complete Deployment Guide

### Prerequisites
```bash
# Verify AWS account access
aws sts get-caller-identity

# Install required tools
aws --version
terraform version  # 1.0+
jq --version
bash --version
```

---

## Method 1: Terraform Deployment

```bash
cd custom

# Create variables file
cat > terraform.tfvars << EOF
aws_region = "us-east-1"
admin_email = "admin@example.com"
project_name = "aws-landing-zone"
organization_name = "My Organization"
budget_amount = "1000"
log_retention_days = 30
EOF

# Initialize
terraform init

# Plan and deploy
terraform plan -out=tfplan
terraform apply tfplan

# Verify
aws organizations describe-organization
aws sso-admin list-instances
aws cloudtrail describe-trails
aws configservice describe-configuration-recorders
```

---

## Method 2: CloudFormation Deployment

```bash
cd cloudformation

# Create parameters file
cat > parameters.json << EOF
[
  {"ParameterKey": "ProjectName", "ParameterValue": "aws-landing-zone"},
  {"ParameterKey": "AdminEmail", "ParameterValue": "admin@example.com"},
  {"ParameterKey": "BudgetAmount", "ParameterValue": "1000"},
  {"ParameterKey": "EnableGuardDuty", "ParameterValue": "true"},
  {"ParameterKey": "EnableSecurityHub", "ParameterValue": "true"},
  {"ParameterKey": "EnableMacie", "ParameterValue": "true"},
  {"ParameterKey": "EnableConfigRules", "ParameterValue": "true"},
  {"ParameterKey": "EnableMultiRegionTrail", "ParameterValue": "true"}
]
EOF

# Validate
aws cloudformation validate-template --template-body file://main.json

# Deploy
chmod +x deploy-landing-zone.sh
./deploy-landing-zone.sh -c

# Monitor
aws cloudformation describe-stacks --stack-name aws-landing-zone
```

---

## Method 3: AWS Control Tower

```bash
cd automation

# Check if Organizations enabled
aws organizations describe-organization

# If not, enable:
aws organizations create-organization --feature-set ALL

# Deploy
chmod +x deploy-control-tower.sh
./deploy-control-tower.sh

# Monitor (takes 30-60 minutes)
aws controltower list-landing-zones
```

---

## Post-Deployment

### Create Child Accounts
```bash
cd automation

./create-account.sh \
  -n "prod-workload-01" \
  -o "Workloads" \
  -e "prod@company.com" \
  -t workload \
  -b "5000"
```

### Configure SSO
```bash
aws identitystore create-user \
  --identity-store-id <ID> \
  --user-name john.doe \
  --display-name "John Doe"
```

### Enable Security Services
```bash
# Enable GuardDuty
aws guardduty create-detector --region us-east-1

# Enable Security Hub
aws securityhub enable-security-hub --region us-east-1

# Enable Macie
aws macie2 enable-macie --region us-east-1
```

---

## Verification Checklist

- [ ] Organizations enabled
- [ ] OUs created (Security, Infrastructure, Workloads, Sandbox)
- [ ] SSO configured
- [ ] CloudTrail enabled
- [ ] AWS Config enabled
- [ ] S3 buckets created and encrypted
- [ ] SNS topics created
- [ ] Budget alerts configured
- [ ] CloudWatch dashboards visible
- [ ] Child accounts can be created

---

## Cleanup / Rollback

### Terraform
```bash
cd custom
terraform destroy -auto-approve
```

### CloudFormation
```bash
aws cloudformation delete-stack --stack-name aws-landing-zone
```

---

**See COST_SUMMARY.md for cost details**
