# Quick Start Guide - Multi-VPC AWS

## 5-Minute Quick Start

### Prerequisites
```bash
terraform version  # >= 1.0
aws --version      # Optional
```

### Step 1: Format & Validate (1 min)
```bash
cd projects/multi-vpc-aws
terraform fmt -recursive .
terraform init
terraform validate
```

### Step 2: Setup SSH Keys (1 min)
```bash
ssh-keygen -t rsa -b 4096 -f ssh_key -P ''
```

### Step 3: Configure Variables (2 min)
```bash
cp terraform.tfvars.example terraform.tfvars
# Edit terraform.tfvars:
# - Set db_password to strong password
# - Change aws_region if needed
```

### Step 4: Plan Deployment (1 min)
```bash
terraform plan -out=tfplan
```

**Expected:** Shows ~115 resources to create

### Step 5: Deploy (20 min on AWS)
```bash
terraform apply tfplan
```

---

## Detailed Commands

### Local Validation (No AWS Charges)

```bash
# Format code
terraform fmt -recursive .

# Initialize
terraform init

# Validate syntax
terraform validate

# Plan (dry-run)
terraform plan

# Plan with save
terraform plan -out=tfplan

# View plan details
terraform show tfplan
```

### AWS Deployment

```bash
# Apply from saved plan
terraform apply tfplan

# Or apply directly (ask for confirmation)
terraform apply

# Destroy all resources
terraform destroy
```

### Troubleshooting

```bash
# Detailed plan output
terraform plan -json | jq

# Check specific resource
terraform state show aws_vpc.main["production"]

# Format issues
terraform fmt -check -recursive .

# List all resources
terraform state list

# Show state summary
terraform show
```

---

## File Structure

```
multi-vpc-aws/
├── main.tf                      # Provider config
├── variables.tf                 # Variable definitions
├── vpcs.tf                      # VPC infrastructure
├── security.tf                  # Security groups & NACLs
├── vpc-peering.tf              # VPC peering setup
├── compute.tf                  # EC2, ASG, ALBs
├── database.tf                 # RDS instances
├── iam_roles.tf                # IAM roles & policies (NEW)
├── outputs.tf                  # Output definitions
├── terraform.tfvars.example    # Config template
├── user_data.sh                # EC2 init script
├── bastion_user_data.sh        # Bastion init script
├── ARCHITECTURE.md             # Architecture docs
├── README.md                   # Project docs
├── LOCAL_TESTING_GUIDE.md      # Testing guide (NEW)
├── COST_BREAKDOWN.md           # Cost details (NEW)
└── ssh_key (generate locally)
```

---

## Cost Breakdown

**Monthly Estimate: $570-$650**

| Component | Cost | Notes |
|-----------|------|-------|
| EC2 (3 × t3.micro) | ~$300 | Production + Dev + Bastion |
| RDS (3 instances) | ~$88 | Multi-AZ + Single-AZ |
| NAT Gateways (4) | ~$128 | 4 × $32/month |
| ALBs (2) | ~$40 | Application Load Balancers |
| Other | ~$15 | Storage, monitoring |
| **TOTAL** | **$570** | Varies by usage |

---

## Architecture Components

✅ **4 VPCs:** Production, Development, DMZ, Shared Services
✅ **36 Subnets:** 12 public, 12 private, 9 database
✅ **8 Security Groups:** Properly segregated
✅ **2 Load Balancers:** ALBs with health checks
✅ **2 Auto Scaling Groups:** CPU-based scaling
✅ **3 RDS Instances:** Multi-AZ & Single-AZ
✅ **5 VPC Peering:** Fully connected
✅ **1 Bastion Host:** SSH access control
✅ **8 CloudWatch Alarms:** Monitoring

---

## Documentation Provided

📄 **README.md** - Project overview & features
📄 **ARCHITECTURE.md** - Detailed design & components
📄 **LOCAL_TESTING_GUIDE.md** - Step-by-step testing
📄 **COST_BREAKDOWN.md** - Cost analysis & optimization
📄 **QUICK_START.md** - This file (5-minute guide)
📄 **DEPLOYMENT_GUIDE.md** - AWS deployment steps

---

## Next Steps

1. Run local tests (no charges)
2. Review terraform plan output
3. Configure AWS credentials
4. Execute terraform apply
5. Monitor AWS resource creation
6. Test infrastructure connectivity

**Estimated Total Time:** 45 minutes

