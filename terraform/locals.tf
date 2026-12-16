locals {
  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
    Component   = "CostGovernance"
    CreatedAt   = timestamp()
  }

  resource_prefix = "${var.project_name}-${var.environment}"

  budget_notifications_80 = {
    comparison_operator = "GREATER_THAN"
    threshold           = 80
    threshold_type      = "PERCENTAGE"
    notification_type   = "ACTUAL"
  }

  budget_notifications_100 = {
    comparison_operator = "GREATER_THAN"
    threshold           = 100
    threshold_type      = "PERCENTAGE"
    notification_type   = "ACTUAL"
  }

  lambda_runtime = "python3.11"
  lambda_timeout = 300
  lambda_memory  = 512
}
