# AWS Landing Zone - Terraform Outputs

output "organization_id" {
  description = "AWS Organization ID"
  value       = aws_organizations_organization.main.id
}

output "organization_arn" {
  description = "AWS Organization ARN"
  value       = aws_organizations_organization.main.arn
}

output "root_id" {
  description = "Root Organizational Unit ID"
  value       = aws_organizations_organization.main.roots[0].id
}

output "security_ou_id" {
  description = "Security Organizational Unit ID"
  value       = aws_organizations_organizational_unit.security.id
}

output "infrastructure_ou_id" {
  description = "Infrastructure Organizational Unit ID"
  value       = aws_organizations_organizational_unit.infrastructure.id
}

output "workloads_ou_id" {
  description = "Workloads Organizational Unit ID"
  value       = aws_organizations_organizational_unit.workloads.id
}

output "sandbox_ou_id" {
  description = "Sandbox Organizational Unit ID"
  value       = aws_organizations_organizational_unit.sandbox.id
}

output "sso_instance_arn" {
  description = "AWS SSO Instance ARN"
  value       = aws_ssoadmin_instance.main.arn
}

output "sso_instance_identity_store_id" {
  description = "AWS SSO Identity Store ID"
  value       = aws_ssoadmin_instance.main.identity_store_id
}

output "administrator_permission_set_arn" {
  description = "Administrator Permission Set ARN"
  value       = aws_ssoadmin_permission_set.administrator.arn
}

output "developer_permission_set_arn" {
  description = "Developer Permission Set ARN"
  value       = aws_ssoadmin_permission_set.developer.arn
}

output "readonly_permission_set_arn" {
  description = "Read-Only Permission Set ARN"
  value       = aws_ssoadmin_permission_set.readonly.arn
}

output "config_bucket_name" {
  description = "AWS Config S3 Bucket Name"
  value       = aws_s3_bucket.config_bucket.bucket
}

output "config_bucket_arn" {
  description = "AWS Config S3 Bucket ARN"
  value       = aws_s3_bucket.config_bucket.arn
}

output "cloudtrail_bucket_name" {
  description = "CloudTrail S3 Bucket Name"
  value       = aws_s3_bucket.cloudtrail_bucket.bucket
}

output "cloudtrail_bucket_arn" {
  description = "CloudTrail S3 Bucket ARN"
  value       = aws_s3_bucket.cloudtrail_bucket.arn
}

output "cloudtrail_arn" {
  description = "CloudTrail ARN"
  value       = aws_cloudtrail.main.arn
}

output "cloudtrail_home_region" {
  description = "CloudTrail Home Region"
  value       = aws_cloudtrail.main.home_region
}

output "config_recorder_id" {
  description = "AWS Config Recorder ID"
  value       = aws_config_configuration_recorder.main.id
}

output "config_recorder_arn" {
  description = "AWS Config Recorder ARN"
  value       = aws_config_configuration_recorder.main.arn
}

output "config_delivery_channel_name" {
  description = "AWS Config Delivery Channel Name"
  value       = aws_config_delivery_channel.main.name
}

output "landing_zone_alerts_topic_arn" {
  description = "Landing Zone Alerts SNS Topic ARN"
  value       = aws_sns_topic.landing_zone_alerts.arn
}

output "security_alerts_topic_arn" {
  description = "Security Alerts SNS Topic ARN"
  value       = aws_sns_topic.security_alerts.arn
}

output "compliance_alerts_topic_arn" {
  description = "Compliance Alerts SNS Topic ARN"
  value       = aws_sns_topic.compliance_alerts.arn
}

output "executive_dashboard_name" {
  description = "Executive Dashboard Name"
  value       = aws_cloudwatch_dashboard.executive.dashboard_name
}

output "security_dashboard_name" {
  description = "Security Dashboard Name"
  value       = aws_cloudwatch_dashboard.security.dashboard_name
}

output "config_log_group_name" {
  description = "Config CloudWatch Log Group Name"
  value       = aws_cloudwatch_log_group.config.name
}

output "cloudtrail_log_group_name" {
  description = "CloudTrail CloudWatch Log Group Name"
  value       = aws_cloudwatch_log_group.cloudtrail.name
}

output "monthly_budget_arn" {
  description = "Monthly Budget ARN"
  value       = aws_budgets_budget.monthly.arn
}

output "config_role_arn" {
  description = "Config IAM Role ARN"
  value       = aws_iam_role.config_role.arn
}

output "deny_root_user_policy_id" {
  description = "Deny Root User SCP Policy ID"
  value       = aws_organizations_policy.deny_root_user.id
}

output "require_mfa_policy_id" {
  description = "Require MFA SCP Policy ID"
  value       = aws_organizations_policy.require_mfa.id
}

output "deployment_region" {
  description = "AWS Region for Deployment"
  value       = var.aws_region
}

output "deployment_summary" {
  description = "Landing Zone Deployment Summary"
  value = {
    organization_id              = aws_organizations_organization.main.id
    management_account_id        = data.aws_caller_identity.current.account_id
    region                       = var.aws_region
    project_name                 = var.project_name
    sso_enabled                  = true
    config_enabled               = true
    cloudtrail_enabled           = true
    multi_region_trail           = aws_cloudtrail.main.is_multi_region_trail
    global_service_events        = aws_cloudtrail.main.include_global_service_events
    s3_data_events               = length(aws_cloudtrail.main.event_selector) > 0
    num_organizational_units     = 4
    num_permission_sets          = 3
    num_sns_topics               = 3
    encryption_enabled           = true
    versioning_enabled           = true
    public_access_blocked        = true
    budget_limit_usd             = var.budget_amount
  }
}
