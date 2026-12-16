# AWS Audit Framework - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### **Prerequisites**
- Python 3.8+ installed
- pip package manager
- Bash shell (Linux/Mac) or PowerShell (Windows)

### **1. Installation**

```bash
# Clone the repository
cd aws-audit-framework

# Install Python dependencies
cd python
pip install -r requirements.txt
```

### **2. Run Your First Audit (No AWS Account Required)**

The framework includes a **local testing mode** that works without AWS credentials:

```bash
# Run with mock data (no AWS connection needed)
cd python
python audit_framework.py --mock-mode --comprehensive
```

### **3. View Results**

Reports are generated in the `reports/` directory:
- **audit_results.json** - Full audit data
- **audit_report.html** - Interactive HTML report
- **audit_summary.csv** - Summary metrics

### **4. Connect to Real AWS (Optional)**

```bash
# Configure AWS credentials
aws configure

# Run audit against your AWS account
python audit_framework.py --comprehensive
```

## 📋 Common Commands

### **Security Audit Only**
```bash
python audit_framework.py --security
```

### **Cost Analysis Only**
```bash
python audit_framework.py --cost
```

### **Validate Configuration**
```bash
python audit_framework.py --validate-config
```

### **Custom Report Format**
```bash
python audit_framework.py --comprehensive --output-format html
```

### **Specific AWS Region**
```bash
python audit_framework.py --comprehensive --region us-west-2
```

## 🔍 Understanding the Output

### **Audit Summary**
```
==================================================
AUDIT SUMMARY
==================================================
Total Findings: 15
Critical: 2
High: 5
Medium: 6
Low: 2
Compliance Score: 75%
Cost Optimization Opportunities: 3
Security Issues: 7
Performance Issues: 1
==================================================
```

### **Report Files**

| File | Purpose | Audience |
|------|---------|----------|
| `audit_results.json` | Complete audit data | DevOps/Engineers |
| `audit_report.html` | Interactive dashboard | Management/Teams |
| `audit_summary.csv` | Metrics for spreadsheets | Financial/Planning |

## ⚙️ Configuration

Edit `config/audit_config.yaml` to:
- Change AWS region
- Enable/disable specific audit modules
- Customize report output directory

```yaml
aws_region: us-east-1
audit_modules:
  security: true
  cost: true
  performance: true
  compliance: true
  infrastructure: true
```

## 🐛 Troubleshooting

### **"Module not found" Error**
```bash
# Ensure dependencies are installed
pip install -r requirements.txt

# Upgrade pip
pip install --upgrade pip
```

### **"AWS credentials not found"**
```bash
# Either configure AWS:
aws configure

# Or run in mock mode:
python audit_framework.py --mock-mode --comprehensive
```

### **Permission Denied on Scripts**
```bash
# Make scripts executable
chmod +x scripts/*.sh
```

## 📚 Next Steps

- 📖 Read [LOCAL_TESTING_GUIDE.md](./LOCAL_TESTING_GUIDE.md) for detailed local testing
- 💰 Check [COST_SUMMARY.md](./COST_SUMMARY.md) for cost optimization insights
- 🚀 Follow [DEPLOY_STEPS.md](./DEPLOY_STEPS.md) for AWS deployment
- 🏗️ Review [ARCHITECTURE.md](./ARCHITECTURE.md) for system design

## 🆘 Support

For issues and questions:
1. Check the troubleshooting section above
2. Review detailed docs in `/docs` directory
3. Check logs in `audit_framework.log`
4. Open an issue on GitHub

---

**Happy Auditing! 🎉**
