# AWS Audit Framework - Deployment Guide

## 🚀 Complete Deployment Walkthrough

### **Prerequisites**

Before deployment, ensure you have:
- ✅ AWS Account with admin access
- ✅ AWS CLI v2.0+ installed
- ✅ Terraform 1.0+ installed
- ✅ Python 3.8+ installed
- ✅ Git installed

## 📋 Step-by-Step Deployment

### **Phase 1: Preparation (5 minutes)**

```bash
# 1. Clone repository
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-audit-framework

# 2. Configure AWS credentials
aws configure

# 3. Verify AWS access
aws sts get-caller-identity
```

### **Phase 2: Python Setup (5 minutes)**

```bash
# 1. Install dependencies
cd python
pip install -r requirements.txt

# 2. Validate configuration
python audit_framework.py --validate-config

# 3. Test local mode
python audit_framework.py --mock-mode --security
```

### **Phase 3: AWS Infrastructure Deployment (15-20 minutes)**

```bash
cd ../terraform

# 1. Initialize Terraform
terraform init

# 2. Review deployment plan
terraform plan \
  -var="project_name=aws-audit-framework" \
  -var="environment=production" \
  -var="alert_email_address=your-email@example.com"

# 3. Deploy infrastructure
terraform apply \
  -var="project_name=aws-audit-framework" \
  -var="environment=production" \
  -var="alert_email_address=your-email@example.com" \
  -auto-approve

# 4. Verify deployment
terraform output
```

### **Phase 4: Configuration & Testing (10 minutes)**

```bash
# 1. Confirm email alerts subscription
# Check email and click confirmation link

cd ../python

# 2. Run first real audit
python audit_framework.py --comprehensive

# 3. Review generated reports
ls -la reports/
open reports/audit_report.html
```

### **Phase 5: Automation Setup (5 minutes)**

```bash
# Lambda will run on schedule (default: Daily at 2 AM UTC)
# Check EventBridge rule
aws events describe-rule \
  --name "aws-audit-framework-scheduled-audit"

# Manual test of scheduled execution
aws lambda invoke \
  --function-name aws-audit-framework-audit-framework \
  /tmp/response.json
```

## ✅ Deployment Validation Checklist

- [ ] AWS credentials configured
- [ ] Python dependencies installed
- [ ] Terraform deployment successful
- [ ] Email alerts confirmed
- [ ] First audit completed
- [ ] Reports generated
- [ ] Lambda scheduled

---

**Successfully deployed! 🎉**
