"""Terraform Variables"""

variable "aws_region" {
  type        = string
  default     = "us-east-1"
  description = "AWS region for deployment"
}

variable "project_name" {
  type        = string
  default     = "aws-rag-platform"
  description = "Project name"
}

variable "environment" {
  type        = string
  default     = "dev"
  description = "Environment: dev, staging, prod"
  
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Environment must be dev, staging, or prod."
  }
}

variable "log_retention_days" {
  type        = number
  default     = 30
  description = "CloudWatch log retention in days"
}

variable "enable_bedrock" {
  type        = bool
  default     = true
  description = "Enable Bedrock integration"
}

variable "bedrock_model_id" {
  type        = string
  default     = "anthropic.claude-3-sonnet-20240229"
  description = "Bedrock model ID to use"
}

variable "vector_store_provider" {
  type        = string
  default     = "opensearch"
  description = "Vector store provider: opensearch, pinecone, weaviate"
  
  validation {
    condition     = contains(["opensearch", "pinecone", "weaviate"], var.vector_store_provider)
    error_message = "Vector store provider must be opensearch, pinecone, or weaviate."
  }
}
