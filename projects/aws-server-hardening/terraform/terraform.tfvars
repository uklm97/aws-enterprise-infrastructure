# AWS Server Hardening Framework - Terraform Variables File
# Edit these values to match your environment

aws_region  = "us-east-1"
project_name = "aws-hardening"
environment = "prod"

enable_linux_hardening             = true
enable_windows_hardening           = true
enable_compliance_monitoring       = true
enable_kms_encryption              = true
enable_stig_compliance             = true
enable_automated_remediation       = false

log_retention_days  = 90
cis_benchmark_level = 2
reporting_format    = "json"

tags = {
  CostCenter = "Security"
  Owner      = "Security-Team"
  Team       = "Infrastructure"
  Compliance = "Required"
}
