terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.primary_region
  alias  = "primary"
}

provider "aws" {
  region = var.secondary_region
  alias  = "secondary"
}

# Primary region resources
resource "aws_vpc" "primary" {
  provider             = aws.primary
  cidr_block           = var.primary_vpc_cidr
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = {
    Name        = "dr-primary-vpc"
    Environment = var.environment
  }
}

# Secondary region resources
resource "aws_vpc" "secondary" {
  provider             = aws.secondary
  cidr_block           = var.secondary_vpc_cidr
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = {
    Name        = "dr-secondary-vpc"
    Environment = var.environment
  }
}

# Primary RDS Database
resource "aws_db_instance" "primary" {
  provider              = aws.primary
  identifier            = "dr-primary-db"
  allocated_storage    = var.db_allocated_storage
  storage_type         = "gp2"
  engine                = "mysql"
  engine_version        = "8.0.28"
  instance_class        = var.db_instance_class
  username              = var.db_username
  password              = var.db_password
  skip_final_snapshot   = true
  multi_az              = true

  tags = {
    Name        = "dr-primary-database"
    Environment = var.environment
  }
}

# Secondary RDS Read Replica
resource "aws_db_instance" "secondary_replica" {
  provider                 = aws.secondary
  identifier               = "dr-secondary-db-replica"
  replicate_source_db      = aws_db_instance.primary.identifier
  skip_final_snapshot      = true

  tags = {
    Name        = "dr-secondary-replica"
    Environment = var.environment
  }

  depends_on = [aws_db_instance.primary]
}

# S3 Bucket for Primary Region
resource "aws_s3_bucket" "primary" {
  provider = aws.primary
  bucket   = "dr-primary-data-${var.environment}-${data.aws_caller_identity.current.account_id}"

  tags = {
    Name        = "dr-primary-bucket"
    Environment = var.environment
  }
}

# S3 Bucket for Secondary Region
resource "aws_s3_bucket" "secondary" {
  provider = aws.secondary
  bucket   = "dr-secondary-data-${var.environment}-${data.aws_caller_identity.current.account_id}"

  tags = {
    Name        = "dr-secondary-bucket"
    Environment = var.environment
  }
}

# S3 Cross-Region Replication
resource "aws_s3_bucket_replication_configuration" "primary_to_secondary" {
  provider   = aws.primary
  depends_on = [aws_s3_bucket_versioning.primary]
  bucket     = aws_s3_bucket.primary.id

  rule {
    id     = "replicate-to-secondary"
    status = "Enabled"

    filter {
      prefix = ""
    }

    destination {
      bucket       = "arn:aws:s3:::${aws_s3_bucket.secondary.id}"
      storage_class = "STANDARD_IA"
    }
  }
}

# Enable versioning for replication
resource "aws_s3_bucket_versioning" "primary" {
  provider = aws.primary
  bucket   = aws_s3_bucket.primary.id

  versioning_configuration {
    status = "Enabled"
  }
}

data "aws_caller_identity" "current" {}
