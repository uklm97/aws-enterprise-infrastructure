# Deployment Guide

## Prerequisites

- AWS Account with admin access
- Terraform installed (v1.0+)
- Python 3.8+
- AWS CLI configured

## Deployment Steps

### Step 1: Prepare AWS Account

```bash
# Configure AWS credentials
aws configure

# Verify access
aws sts get-caller-identity
```

### Step 2: Deploy Infrastructure with Terraform

```bash
cd terraform

# Initialize Terraform
terraform init

# Review changes
terraform plan

# Apply changes
terraform apply

# Save outputs
terraform output > deployment_info.txt
```

### Step 3: Deploy Hardening Framework

```bash
# Back to root directory
cd ..

# Install Python dependencies
pip install -r requirements.txt

# Configure framework
cp config/hardening_config.example.json config/hardening_config.json
# Edit config/hardening_config.json with your settings

# Test deployment
python test_framework.py
```

### Step 4: Deploy to EC2 Instances

```bash
# Using Systems Manager
python scripts/deploy_agents.py --target-tag "Environment:prod"

# Or using Ansible
ansible-playbook -i inventory.ini ansible/linux_hardening.yml
```

### Step 5: Verify Deployment

```bash
# Check logs
aws logs tail /aws/hardening/aws-hardening --follow

# Check S3 reports
aws s3 ls s3://aws-hardening-reports-123456789/

# Run assessment
python -m scripts.assess --server 10.0.0.100 --os linux
```

## Configuration

Edit `config/hardening_config.json`:

```json
{
  "aws_region": "us-east-1",
  "cis_benchmark_level": 2,
  "enforce_hardening": false,
  "log_retention_days": 90
}
```

## Post-Deployment

1. Review initial reports
2. Configure alerting
3. Set up compliance schedule
4. Train team on tool usage

## Troubleshooting

### No permissions error
```bash
# Check IAM role
aws iam list-role-policies --role-name aws-hardening-hardening-role

# Update policy
aws iam put-role-policy --role-name <role> --policy-name <name> --policy-document file://policy.json
```

### Logs not appearing
```bash
# Check CloudWatch log group
aws logs describe-log-groups --log-group-name-prefix /aws/hardening

# View latest logs
aws logs tail /aws/hardening/aws-hardening --since 1h
```

### Framework not starting
```bash
# Check Python installation
python --version

# Verify dependencies
pip list | grep -E "boto3|colorama"

# Run tests
python test_framework.py
```

## Rollback

```bash
# To remove infrastructure
cd terraform
terraform destroy --auto-approve

# To uninstall framework
pip uninstall -r requirements.txt -y
rm -rf venv/
```

## Support

- Check CloudWatch Logs: `/aws/hardening/aws-hardening`
- Review S3 Reports: Check S3 bucket
- Check Framework Logs: Look in `logs/` directory

---
**Last Updated**: 2026-12-20
