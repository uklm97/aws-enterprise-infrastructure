# AWS Audit Framework - Architecture

## 🏗️ System Architecture

### **High-Level Components**

```
AWS Audit Framework Components:
- Python audit modules (Security, Cost, Performance, Compliance, Infrastructure)
- Terraform infrastructure-as-code (Lambda, S3, SNS, CloudWatch, EventBridge)
- Deployment scripts (Bash automation)
- Configuration management (YAML configs)
- Report generation (JSON, HTML, CSV, PDF)
```

## 📦 Component Architecture

### **1. Audit Framework (Python)**

**Location**: `python/`

**Core Modules**:
- `audit_framework.py` - Orchestrator
- `security_audit.py` - Security checks
- `cost_audit.py` - Cost analysis
- `performance_audit.py` - Performance metrics
- `compliance_audit.py` - Compliance checks
- `infrastructure_audit.py` - Inventory & drift

**Utils**:
- `aws_client.py` - AWS API client management
- `config.py` - Configuration loading
- `report_generator.py` - Report generation

### **2. Infrastructure (Terraform)**

**Location**: `terraform/`

**Key Resources**:
- S3 Bucket: Audit logs storage
- Lambda: Scheduled audit execution
- SNS: Alert notifications
- CloudWatch: Logging & dashboards
- EventBridge: Scheduling
- IAM: Roles & policies

### **3. Automation (Bash Scripts)**

**Location**: `scripts/`

**Main Scripts**:
- `run_audit.sh` - Execute audits
- `deploy_audit_framework.sh` - Deploy infrastructure
- `generate_report.sh` - Generate reports

## 🔄 Execution Flow

### **Local Execution**

```
python audit_framework.py --comprehensive
    ↓
Load Configuration
    ↓
Initialize AWS Clients
    ↓
Run all audit modules
    ├─ Security Audit
    ├─ Cost Audit
    ├─ Performance Audit
    ├─ Compliance Audit
    └─ Infrastructure Audit
    ↓
Generate Reports (JSON, HTML, CSV, PDF)
    ↓
Display Summary
```

### **AWS Lambda Execution (Scheduled)**

```
EventBridge Trigger (Cron: Daily 2 AM UTC)
    ↓
Lambda Function invoked
    ↓
Runs same audit code as local
    ↓
Stores results in S3
    ↓
Publishes metrics to CloudWatch
    ↓
Sends SNS notification (if issues)
```

## 🔐 Security Design

### **IAM Permissions (Least Privilege)**

Each audit module requires only necessary permissions:
- **Security Audit**: IAM, EC2, S3, RDS, KMS, CloudTrail
- **Cost Audit**: Cost Explorer
- **Performance Audit**: CloudWatch
- **Compliance Audit**: Config, Security Hub, GuardDuty

### **Data Protection**

- ✅ Encryption at rest (S3 AES-256)
- ✅ Encryption in transit (TLS/HTTPS)
- ✅ S3 public access blocked
- ✅ CloudWatch logs encrypted
- ✅ No hardcoded credentials

## 📊 Module Dependencies

```
audit_framework.py (Orchestrator)
  ├─► utils/config.py
  ├─► utils/aws_client.py
  ├─► security_audit.py
  ├─► cost_audit.py
  ├─► performance_audit.py
  ├─► compliance_audit.py
  ├─► infrastructure_audit.py
  └─► utils/report_generator.py
```

## ⚡ Performance

| Component | Time | Cost |
|-----------|------|------|
| Security Audit | 2-5 sec | Low |
| Cost Audit | 1-2 sec | Low |
| Performance Audit | 1-2 sec | Low |
| Compliance Audit | 1-2 sec | Low |
| Comprehensive | 5-10 sec | Low |

## 🛡️ Error Handling

The framework gracefully handles:
- ✅ Missing AWS credentials
- ✅ Missing boto3 library
- ✅ API rate limiting
- ✅ Insufficient permissions
- ✅ Network timeouts
- ✅ Invalid configuration
- ✅ Service unavailability

---

**Designed for scalability, security, and ease of use!**
