# Quick Deploy Steps

## Prerequisites
```bash
✅ terraform validate           # Code is valid
✅ ssh-keygen ssh_key           # Keys generated
✅ terraform.tfvars configured  # Variables set
✅ aws configure                # AWS credentials
```

## 5-Step Deployment

### 1. Review Plan
```bash
terraform plan -out=tfplan
# Review ~115 resources
```

### 2. Apply Configuration
```bash
terraform apply tfplan
# Monitor creation (5-15 minutes)
```

### 3. Get Access Information
```bash
terraform output production_alb_dns_name
terraform output bastion_public_ip
```

### 4. Test Connectivity
```bash
# Access bastion
ssh -i ssh_key ec2-user@<bastion-ip>

# From bastion, test other environments
# Access web via ALB
curl http://<alb-dns>
```

### 5. Verify Resources
```bash
aws ec2 describe-instances --filters "Name=tag:Project,Values=multi-vpc-demo"
aws rds describe-db-instances --query 'DBInstances[*].[DBInstanceIdentifier,DBInstanceStatus]'
```

## Cleanup
```bash
terraform destroy -auto-approve
```

## Documentation Provided

📄 **QUICK_START.md** - 5-minute setup
📄 **LOCAL_TESTING_GUIDE.md** - Testing without AWS
📄 **COST_SUMMARY.md** - $573/month breakdown
📄 **DEPLOY_STEPS.md** - This file (quick reference)
📄 **ARCHITECTURE.md** - Detailed design
📄 **README.md** - Project overview

**All files include detailed explanations and troubleshooting.**

