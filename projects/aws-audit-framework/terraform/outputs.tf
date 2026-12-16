output "s3_bucket_name" {
  description = "Name of the S3 bucket for audit logs"
  value       = aws_s3_bucket.audit_logs.bucket
}

output "s3_bucket_arn" {
  description = "ARN of the S3 bucket"
  value       = aws_s3_bucket.audit_logs.arn
}

output "lambda_function_name" {
  description = "Name of the Lambda function"
  value       = aws_lambda_function.audit_framework.function_name
}

output "lambda_function_arn" {
  description = "ARN of the Lambda function"
  value       = aws_lambda_function.audit_framework.arn
}

output "sns_topic_arn" {
  description = "ARN of the SNS topic for audit alerts"
  value       = aws_sns_topic.audit_alerts.arn
}

output "sns_topic_name" {
  description = "Name of the SNS topic"
  value       = aws_sns_topic.audit_alerts.name
}

output "cloudwatch_log_group_name" {
  description = "Name of the CloudWatch log group"
  value       = aws_cloudwatch_log_group.audit_framework.name
}

output "cloudwatch_log_group_arn" {
  description = "ARN of the CloudWatch log group"
  value       = aws_cloudwatch_log_group.audit_framework.arn
}

output "eventbridge_rule_name" {
  description = "Name of the EventBridge rule for scheduled audits"
  value       = aws_cloudwatch_event_rule.scheduled_audit.name
}

output "eventbridge_rule_arn" {
  description = "ARN of the EventBridge rule"
  value       = aws_cloudwatch_event_rule.scheduled_audit.arn
}

output "iam_role_arn" {
  description = "ARN of the IAM role for audit framework"
  value       = aws_iam_role.audit_framework_role.arn
}

output "iam_role_name" {
  description = "Name of the IAM role"
  value       = aws_iam_role.audit_framework_role.name
}

output "cloudwatch_dashboard_url" {
  description = "URL to the CloudWatch dashboard"
  value       = "https://console.aws.amazon.com/cloudwatch/home?region=${var.aws_region}#dashboards:name=${aws_cloudwatch_dashboard.audit_framework.dashboard_name}"
}

output "deployment_summary" {
  description = "Summary of deployed resources"
  value = {
    project_name  = var.project_name
    environment   = var.environment
    aws_region    = var.aws_region
    audit_schedule = var.audit_schedule
    audit_logs_bucket = aws_s3_bucket.audit_logs.bucket
    lambda_function = aws_lambda_function.audit_framework.function_name
    sns_notifications = aws_sns_topic.audit_alerts.name
    log_retention_days = var.log_retention_days
  }
}
