# AWS Landing Zone - Local Testing Guide

## 🧪 Testing Without AWS Deployment

This guide explains how to validate the landing zone infrastructure locally **before** deploying to AWS.

---

## 1. Terraform Validation

### Syntax & Format Check
```bash
cd custom

# Check syntax
terraform fmt -check -diff

# Format all files
terraform fmt -recursive

# Validate configuration
terraform init -backend=false
terraform validate
```

### Variable Validation
```bash
# Check all variables are defined
terraform plan -var-file=terraform.tfvars.example

# Generate plan file (without applying)
terraform plan -out=tfplan
```

### Security Scan
```bash
# Install checkov
pip install checkov

# Scan Terraform files
checkov -d custom/ --framework terraform
```

---

## 2. CloudFormation Validation

### Template Syntax Check
```bash
cd cloudformation

# Validate template without AWS
aws cloudformation validate-template --template-body file://main.json

# Check for common errors
cfn-lint main.json  # Install: pip install cfn-lint
```

### Generate Change Set (Dry Run)
```bash
# Create change set (doesn't deploy)
aws cloudformation create-change-set \
  --stack-name aws-landing-zone-test \
  --change-set-name test-changeset \
  --template-body file://main.json \
  --parameters file://parameters.json \
  --capabilities CAPABILITY_NAMED_IAM

# Delete without executing
aws cloudformation delete-change-set \
  --change-set-name test-changeset \
  --stack-name aws-landing-zone-test
```

---

## 3. Script Validation

### Bash Script Validation
```bash
cd automation

# Check script syntax
bash -n deploy-control-tower.sh
bash -n create-account.sh
bash -n ../cloudformation/deploy-landing-zone.sh

# Run shellcheck
shellcheck deploy-control-tower.sh
shellcheck create-account.sh
```

---

## 4. Infrastructure as Code Analysis

### Cost Estimation
```bash
cd custom

# Manual cost estimation:
# - CloudTrail: ~$0.10 per 100K events = ~$10/month avg
# - S3 storage: ~$0.023 per GB = minimal for logs
# - Config: ~$0.001 per config item/month = ~$10-20/month
# - SNS: Free tier covers most use cases
# Total estimated: $20-50/month
```

---

## 5. Policy & Security Validation

### IAM Policy Validation
```bash
# Validate policy documents
aws accessanalyzer validate-policy \
  --policy-document file://policy.json \
  --policy-type IDENTITY_POLICY
```

### JSON Validation
```bash
# Validate CloudFormation JSON
jq . cloudformation/main.json > /dev/null && echo "Valid JSON"
jq . cloudformation/parameters.json > /dev/null && echo "Valid JSON"
```

---

## 6. Linting & Code Quality

### Install Analysis Tools
```bash
# Terraform Linter
brew install tflint  # macOS

# CFN Lint
pip install cfn-lint

# Shellcheck
brew install shellcheck  # macOS
apt-get install shellcheck  # Ubuntu
```

### Run Linters
```bash
# Terraform linting
cd custom
tflint

# CloudFormation linting
cd ../cloudformation
cfn-lint main.json

# Bash linting
cd ../automation
shellcheck *.sh
```

---

## 7. Test Coverage

### Terraform Tests
```bash
cd custom

# Plan output size
terraform plan | wc -l

# Resource count
terraform plan | grep "^aws_" | wc -l
```

### CloudFormation Tests
```bash
cd ../cloudformation

# Parse template and count resources
jq '.Resources | keys | length' main.json

# List resource types
jq '.Resources | keys[] as $k | .[$k].Type' main.json | sort | uniq -c
```

---

## 8. Local Test Execution

### Terraform Local Test
```bash
cd custom

# Initialize local backend
terraform init -backend=false

# Validate syntax
terraform validate

# Plan with example vars
terraform plan \
  -var="aws_region=us-east-1" \
  -var="admin_email=admin@example.com"

# Format check
terraform fmt -check
```

---

## 9. Pre-AWS Checklist

- [ ] All Terraform files pass `terraform validate`
- [ ] All Terraform files are formatted correctly
- [ ] CloudFormation template passes validation
- [ ] All shell scripts pass `shellcheck`
- [ ] No hardcoded sensitive values
- [ ] All variables have descriptions
- [ ] README is complete
- [ ] Security policies follow least-privilege

### Estimated Monthly Cost
| Component | Cost |
|-----------|------|
| CloudTrail | $10/month |
| AWS Config | $15/month |
| S3 Storage | $5/month |
| SNS (alerts) | $1/month |
| CloudWatch | $5/month |
| **Total** | **~$36/month** |

---

**Next**: See DEPLOY_STEPS.md for AWS deployment guide.
