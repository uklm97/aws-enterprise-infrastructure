# AWS Server Hardening Framework - Terraform Main Configuration
# This Terraform code deploys the hardening framework infrastructure

terraform {
  required_version = ">= 1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region

  default_tags {
    tags = {
      Environment = var.environment
      Project     = var.project_name
      ManagedBy   = "Terraform"
      CreatedDate = var.created_date
    }
  }
}

# KMS Key for encryption
resource "aws_kms_key" "hardening" {
  description             = "${var.project_name} KMS key"
  deletion_window_in_days = 10
  enable_key_rotation     = true

  tags = {
    Name = "${var.project_name}-key"
  }
}

resource "aws_kms_alias" "hardening" {
  name          = "alias/${var.project_name}-hardening"
  target_key_id = aws_kms_key.hardening.key_id
}

# CloudWatch Log Group for hardening logs
resource "aws_cloudwatch_log_group" "hardening" {
  name              = "/aws/hardening/${var.project_name}"
  retention_in_days = 90

  kms_key_id = aws_kms_key.hardening.arn

  tags = {
    Name = "${var.project_name}-logs"
  }
}

# S3 Bucket for reports and logs
resource "aws_s3_bucket" "hardening_reports" {
  bucket = "${var.project_name}-hardening-reports-${data.aws_caller_identity.current.account_id}"

  tags = {
    Name = "${var.project_name}-reports"
  }
}

resource "aws_s3_bucket_versioning" "hardening_reports" {
  bucket = aws_s3_bucket.hardening_reports.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "hardening_reports" {
  bucket = aws_s3_bucket.hardening_reports.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm     = "aws:kms"
      kms_master_key_id = aws_kms_key.hardening.arn
    }
  }
}

resource "aws_s3_bucket_public_access_block" "hardening_reports" {
  bucket = aws_s3_bucket.hardening_reports.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# IAM Role for hardening instances
resource "aws_iam_role" "hardening_role" {
  name = "${var.project_name}-hardening-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "ec2.amazonaws.com"
        }
      }
    ]
  })
}

resource "aws_iam_instance_profile" "hardening_profile" {
  name = "${var.project_name}-hardening-profile"
  role = aws_iam_role.hardening_role.name
}

resource "aws_iam_role_policy" "hardening_policy" {
  name = "${var.project_name}-hardening-policy"
  role = aws_iam_role.hardening_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "s3:PutObject",
          "s3:GetObject",
          "s3:ListBucket"
        ]
        Resource = [
          aws_s3_bucket.hardening_reports.arn,
          "${aws_s3_bucket.hardening_reports.arn}/*"
        ]
      },
      {
        Effect = "Allow"
        Action = [
          "logs:CreateLogStream",
          "logs:PutLogEvents",
          "logs:CreateLogGroup"
        ]
        Resource = "${aws_cloudwatch_log_group.hardening.arn}:*"
      },
      {
        Effect = "Allow"
        Action = [
          "kms:Decrypt",
          "kms:GenerateDataKey"
        ]
        Resource = aws_kms_key.hardening.arn
      },
      {
        Effect = "Allow"
        Action = [
          "ssm:SendCommand",
          "ssm:GetCommandInvocation",
          "ssm:ListCommandInvocations"
        ]
        Resource = "*"
      },
      {
        Effect = "Allow"
        Action = [
          "ec2:DescribeInstances",
          "ec2:DescribeTags",
          "ec2:DescribeSecurityGroups"
        ]
        Resource = "*"
      }
    ]
  })
}

# Data source for current AWS account
data "aws_caller_identity" "current" {}
data "aws_region" "current" {}

# Output values
output "log_group_name" {
  value       = aws_cloudwatch_log_group.hardening.name
  description = "CloudWatch log group for hardening logs"
}

output "reports_bucket" {
  value       = aws_s3_bucket.hardening_reports.id
  description = "S3 bucket for hardening reports"
}

output "iam_role_arn" {
  value       = aws_iam_role.hardening_role.arn
  description = "IAM role ARN for hardening instances"
}

output "kms_key_arn" {
  value       = aws_kms_key.hardening.arn
  description = "KMS key ARN for encryption"
}
