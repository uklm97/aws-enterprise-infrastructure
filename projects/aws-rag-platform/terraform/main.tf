"""
AWS RAG Platform Infrastructure
Terraform configuration for deploying RAG platform components
"""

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
      Project     = var.project_name
      Environment = var.environment
      ManagedBy   = "Terraform"
      CreatedAt   = timestamp()
    }
  }
}

# S3 Bucket for documents
resource "aws_s3_bucket" "documents" {
  bucket = "${var.project_name}-documents-${var.environment}"
  
  tags = {
    Name = "${var.project_name}-documents"
  }
}

# S3 Bucket versioning
resource "aws_s3_bucket_versioning" "documents" {
  bucket = aws_s3_bucket.documents.id
  
  versioning_configuration {
    status = "Enabled"
  }
}

# S3 Bucket encryption
resource "aws_s3_bucket_server_side_encryption_configuration" "documents" {
  bucket = aws_s3_bucket.documents.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

# S3 Bucket for artifacts
resource "aws_s3_bucket" "artifacts" {
  bucket = "${var.project_name}-artifacts-${var.environment}"
  
  tags = {
    Name = "${var.project_name}-artifacts"
  }
}

# S3 Bucket versioning for artifacts
resource "aws_s3_bucket_versioning" "artifacts" {
  bucket = aws_s3_bucket.artifacts.id
  
  versioning_configuration {
    status = "Enabled"
  }
}

# CloudWatch Log Group
resource "aws_cloudwatch_log_group" "rag_platform" {
  name              = "/aws/rag-platform/${var.environment}"
  retention_in_days = var.log_retention_days
  
  tags = {
    Name = "rag-platform-logs"
  }
}

# IAM Role for RAG Platform
resource "aws_iam_role" "rag_platform_role" {
  name = "${var.project_name}-role-${var.environment}"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "lambda.amazonaws.com"
        }
      },
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          AWS = "arn:aws:iam::${data.aws_caller_identity.current.account_id}:root"
        }
      }
    ]
  })
}

# IAM Policy for S3 access
resource "aws_iam_role_policy" "rag_platform_s3" {
  name = "${var.project_name}-s3-policy"
  role = aws_iam_role.rag_platform_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "s3:GetObject",
          "s3:PutObject",
          "s3:DeleteObject",
          "s3:ListBucket"
        ]
        Resource = [
          aws_s3_bucket.documents.arn,
          "${aws_s3_bucket.documents.arn}/*",
          aws_s3_bucket.artifacts.arn,
          "${aws_s3_bucket.artifacts.arn}/*"
        ]
      }
    ]
  })
}

# IAM Policy for Bedrock access
resource "aws_iam_role_policy" "rag_platform_bedrock" {
  name = "${var.project_name}-bedrock-policy"
  role = aws_iam_role.rag_platform_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "bedrock:InvokeModel",
          "bedrock:ListFoundationModels"
        ]
        Resource = "*"
      }
    ]
  })
}

# IAM Policy for CloudWatch
resource "aws_iam_role_policy" "rag_platform_cloudwatch" {
  name = "${var.project_name}-cloudwatch-policy"
  role = aws_iam_role.rag_platform_role.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "logs:CreateLogStream",
          "logs:PutLogEvents",
          "cloudwatch:PutMetricData"
        ]
        Resource = "*"
      }
    ]
  })
}

# Data source for current AWS account
data "aws_caller_identity" "current" {}

# Outputs
output "documents_bucket_name" {
  value       = aws_s3_bucket.documents.id
  description = "Name of the documents S3 bucket"
}

output "artifacts_bucket_name" {
  value       = aws_s3_bucket.artifacts.id
  description = "Name of the artifacts S3 bucket"
}

output "log_group_name" {
  value       = aws_cloudwatch_log_group.rag_platform.name
  description = "Name of the CloudWatch log group"
}

output "rag_platform_role_arn" {
  value       = aws_iam_role.rag_platform_role.arn
  description = "ARN of the RAG platform IAM role"
}
