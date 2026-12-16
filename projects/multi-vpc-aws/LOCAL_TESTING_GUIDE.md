# Multi-VPC AWS - Local Testing Guide

## Testing Without AWS Deployment

### Terraform Validation

```bash
cd projects/multi-vpc-aws

# Validate syntax
terraform validate

# Format check
terraform fmt -check

# Plan preview (without applying)
terraform plan -out=tfplan
```

### CloudFormation Validation

```bash
cd projects/multi-vpc-aws/cloudformation

# Validate template
aws cloudformation validate-template --template-body file://main.json

# Check syntax
python -m json.tool main.json > /dev/null && echo "Valid JSON"
```

### Security Scanning

```bash
# Check for hardcoded values
grep -r "FIXME\|TODO\|hardcoded" .

# Verify no credentials in files
grep -r "aws_access_key\|aws_secret" .
```

### Cost Estimation

```bash
# Without deployment
terraform plan -out=tfplan
terraform show tfplan | grep -E "^aws_"

# Total resources: typically 60-80 for multi-VPC setup
```

### Pre-Deployment Checklist

- [ ] Terraform validates successfully
- [ ] CloudFormation template is valid JSON
- [ ] No hardcoded credentials found
- [ ] Variables configured in terraform.tfvars
- [ ] SSH keys generated
- [ ] AWS CLI credentials configured

## ✅ Local Testing Complete

No AWS account needed for validation!
