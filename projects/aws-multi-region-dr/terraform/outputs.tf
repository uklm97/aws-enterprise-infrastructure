output "primary_vpc_id" {
  description = "Primary VPC ID"
  value       = aws_vpc.primary.id
}

output "secondary_vpc_id" {
  description = "Secondary VPC ID"
  value       = aws_vpc.secondary.id
}

output "primary_db_endpoint" {
  description = "Primary RDS endpoint"
  value       = aws_db_instance.primary.endpoint
  sensitive   = true
}

output "secondary_db_endpoint" {
  description = "Secondary RDS replica endpoint"
  value       = aws_db_instance.secondary_replica.endpoint
  sensitive   = true
}

output "primary_s3_bucket" {
  description = "Primary S3 bucket name"
  value       = aws_s3_bucket.primary.bucket
}

output "secondary_s3_bucket" {
  description = "Secondary S3 bucket name"
  value       = aws_s3_bucket.secondary.bucket
}

output "dr_configuration" {
  description = "DR configuration summary"
  value = {
    primary_region  = var.primary_region
    secondary_region = var.secondary_region
    rto_minutes     = var.rto_minutes
    rpo_minutes     = var.rpo_minutes
    environment     = var.environment
  }
}
