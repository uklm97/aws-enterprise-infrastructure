output "iot_endpoint" {
  value       = data.aws_iot_endpoint.current.endpoint_address
  description = "AWS IoT endpoint for device connection"
}

output "iot_policy_name" {
  value       = aws_iot_policy.device_policy.name
  description = "Name of the IoT device policy"
}

output "device_type_arn" {
  value       = aws_iot_thing_type.edge_device.arn
  description = "ARN of the device thing type"
}

output "cloudwatch_log_group" {
  value       = aws_cloudwatch_log_group.iot_logs.name
  description = "CloudWatch log group for IoT"
}

output "aws_region" {
  value       = var.aws_region
  description = "AWS region where resources are deployed"
}

output "project_name" {
  value       = var.project_name
  description = "Project name"
}

output "environment" {
  value       = var.environment
  description = "Environment"
}
