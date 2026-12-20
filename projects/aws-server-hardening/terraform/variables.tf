# AWS Server Hardening Framework - Terraform Variables

variable "aws_region" {
  description = "AWS region for resources"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Project name for resource naming"
  type        = string
  default     = "aws-hardening"
}

variable "environment" {
  description = "Environment (dev, staging, prod)"
  type        = string
  default     = "prod"

  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Environment must be dev, staging, or prod."
  }
}

variable "created_date" {
  description = "Date when resources were created"
  type        = string
  default     = ""
}

variable "enable_linux_hardening" {
  description = "Enable Linux hardening"
  type        = bool
  default     = true
}

variable "enable_windows_hardening" {
  description = "Enable Windows hardening"
  type        = bool
  default     = true
}

variable "enable_compliance_monitoring" {
  description = "Enable compliance monitoring"
  type        = bool
  default     = true
}

variable "log_retention_days" {
  description = "CloudWatch log retention in days"
  type        = number
  default     = 90

  validation {
    condition     = var.log_retention_days > 0 && var.log_retention_days <= 3653
    error_message = "Log retention must be between 1 and 3653 days."
  }
}

variable "enable_kms_encryption" {
  description = "Enable KMS encryption for logs and S3"
  type        = bool
  default     = true
}

variable "tags" {
  description = "Additional tags for resources"
  type        = map(string)
  default = {
    CostCenter = "Security"
    Owner      = "Security-Team"
  }
}

variable "cis_benchmark_level" {
  description = "CIS Benchmark level (1 or 2)"
  type        = number
  default     = 2

  validation {
    condition     = contains([1, 2], var.cis_benchmark_level)
    error_message = "CIS Benchmark level must be 1 or 2."
  }
}

variable "enable_stig_compliance" {
  description = "Enable STIG compliance checks"
  type        = bool
  default     = true
}

variable "reporting_format" {
  description = "Report output format (json, text, html)"
  type        = string
  default     = "json"

  validation {
    condition     = contains(["json", "text", "html"], var.reporting_format)
    error_message = "Reporting format must be json, text, or html."
  }
}

variable "enable_automated_remediation" {
  description = "Enable automated remediation of findings"
  type        = bool
  default     = false
}
