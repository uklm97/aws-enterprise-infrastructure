variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "environment" {
  description = "Environment name (dev, staging, prod)"
  type        = string
  default     = "dev"
}

variable "project_name" {
  description = "Project name for resource naming"
  type        = string
  default     = "aws-edge-iot"
}

variable "log_retention_days" {
  description = "CloudWatch log retention in days"
  type        = number
  default     = 30
}

variable "enable_analytics" {
  description = "Enable IoT Analytics"
  type        = bool
  default     = true
}

variable "enable_greengrass" {
  description = "Enable AWS IoT Greengrass"
  type        = bool
  default     = false
}

variable "device_quota" {
  description = "Maximum number of devices to support"
  type        = number
  default     = 1000
}

variable "tags" {
  description = "Additional tags to apply to resources"
  type        = map(string)
  default     = {}
}
