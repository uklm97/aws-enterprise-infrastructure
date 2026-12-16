output "sns_topics" {
  description = "SNS topic ARNs"
  value = {
    cost_alerts          = try(aws_sns_topic.cost_alerts[0].arn, "")
    budget_alerts        = try(aws_sns_topic.budget_alerts[0].arn, "")
    optimization_reports = try(aws_sns_topic.optimization_reports[0].arn, "")
  }
}

output "cloudwatch_dashboard" {
  description = "CloudWatch dashboard name"
  value       = try(aws_cloudwatch_dashboard.cost_governance[0].dashboard_name, "")
}

output "cloudwatch_alarms" {
  description = "CloudWatch alarm names"
  value = {
    daily_cost_threshold   = try(aws_cloudwatch_metric_alarm.daily_cost[0].alarm_name, "")
    monthly_cost_threshold = try(aws_cloudwatch_metric_alarm.monthly_cost[0].alarm_name, "")
  }
}

output "s3_bucket" {
  description = "S3 bucket for cost reports"
  value       = try(aws_s3_bucket.cost_reports[0].bucket, "")
}

output "lambda_functions" {
  description = "Lambda function ARNs"
  value = {
    cost_optimization = try(aws_lambda_function.cost_automation[0].arn, "")
  }
}

output "account_id" {
  description = "AWS Account ID"
  value       = data.aws_caller_identity.current.account_id
}

output "region" {
  description = "AWS Region"
  value       = data.aws_region.current.name
}
