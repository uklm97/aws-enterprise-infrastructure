# Configuration Guide

## Configuration Files

### Main Configuration: `config/hardening_config.json`

```json
{
  "aws": {
    "region": "us-east-1",
    "assume_role": false,
    "role_arn": ""
  },
  "linux": {
    "enabled": true,
    "cis_benchmark": "2.0.0",
    "enforce_hardening": false,
    "checks": ["ssh", "firewall", "permissions", "users"]
  },
  "windows": {
    "enabled": true,
    "enforce_hardening": false,
    "checks": ["registry", "policy", "accounts", "firewall"]
  },
  "compliance": {
    "standards": ["cis", "stig"],
    "report_format": "json",
    "report_location": "s3://bucket/reports"
  },
  "monitoring": {
    "enabled": true,
    "log_level": "INFO",
    "log_group": "/aws/hardening/aws-hardening"
  }
}
```

## CIS Benchmark Configuration

### Level 1: Basic Hardening
- SSH hardening
- Firewall configuration
- File permissions
- User account management

### Level 2: Advanced Security
- All Level 1 controls
- Advanced kernel parameters
- SELinux/AppArmor configuration
- Detailed auditing

Enable by setting in config:
```json
{
  "linux": {
    "cis_benchmark": "2.0.0",
    "cis_level": 2
  }
}
```

## Linux Hardening Options

```json
{
  "linux": {
    "ssh_hardening": {
      "disable_password_auth": true,
      "disable_root_login": true,
      "enable_mfa": true,
      "port": 22
    },
    "firewall": {
      "enabled": true,
      "default_policy": "drop",
      "allowed_ports": [22, 443]
    },
    "file_permissions": {
      "enforce": true,
      "audit_log": true
    }
  }
}
```

## Windows Hardening Options

```json
{
  "windows": {
    "registry_hardening": {
      "enforce": true,
      "audit": true
    },
    "group_policy": {
      "password_policy": {
        "min_length": 14,
        "max_age_days": 90,
        "complexity": true
      }
    },
    "firewall": {
      "enabled": true,
      "inbound_policy": "block",
      "outbound_policy": "allow"
    }
  }
}
```

## Compliance Options

```json
{
  "compliance": {
    "standards": ["cis", "stig", "pci-dss"],
    "auto_remediation": false,
    "report_schedule": "daily",
    "notify_on_failure": true,
    "notification_email": "security@company.com"
  }
}
```

## Monitoring Options

```json
{
  "monitoring": {
    "enabled": true,
    "collect_metrics": true,
    "metrics_namespace": "AWS/Hardening",
    "log_level": "INFO",
    "export_to_s3": true,
    "export_to_cloudwatch": true
  }
}
```

## Environment Variables

```bash
# AWS Configuration
export AWS_PROFILE=default
export AWS_REGION=us-east-1

# Framework Configuration
export HARDENING_CONFIG_FILE=config/hardening_config.json
export HARDENING_LOG_LEVEL=INFO
export HARDENING_REPORT_DIR=reports

# AWS CloudWatch
export AWS_LOGS_GROUP=/aws/hardening/aws-hardening
```

## Custom Policies

Create custom security policies in YAML:

```yaml
# config/custom_policies.yaml
policies:
  - name: "Custom Firewall Rules"
    description: "Company-specific firewall requirements"
    checks:
      - id: "FW-001"
        description: "Allow internal networks"
        severity: "HIGH"
        
  - name: "Password Policy"
    description: "Company password requirements"
    checks:
      - min_length: 16
      - require_uppercase: true
      - require_numbers: true
```

## Terraform Variables

Edit `terraform/terraform.tfvars`:

```hcl
aws_region                       = "us-east-1"
project_name                     = "aws-hardening"
environment                      = "prod"
enable_linux_hardening           = true
enable_windows_hardening         = true
enable_compliance_monitoring     = true
log_retention_days               = 90
cis_benchmark_level              = 2
```

## Advanced Configuration

### Multi-Region Deployment

```json
{
  "aws": {
    "regions": [
      "us-east-1",
      "us-west-2",
      "eu-west-1"
    ]
  }
}
```

### Role-Based Access

```json
{
  "access_control": {
    "read_only_role": "arn:aws:iam::xxx:role/SecurityReadOnly",
    "admin_role": "arn:aws:iam::xxx:role/SecurityAdmin"
  }
}
```

### Scheduled Scanning

```json
{
  "scheduling": {
    "assessment_frequency": "daily",
    "assessment_time": "02:00 UTC",
    "compliance_check_frequency": "hourly",
    "report_generation": "daily"
  }
}
```

## Validation

Validate configuration:

```bash
# Check JSON syntax
python -m json.tool config/hardening_config.json

# Validate configuration
python scripts/validate_config.py --config config/hardening_config.json
```

## Backup Configuration

```bash
# Backup current configuration
cp config/hardening_config.json config/hardening_config.json.backup

# Version control
git add config/hardening_config.json
git commit -m "Update hardening configuration"
```

---
**Last Updated**: 2026-12-20
