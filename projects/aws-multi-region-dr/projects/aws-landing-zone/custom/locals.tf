# AWS Landing Zone - Local Values & Computed Configuration

locals {
  # Common tags for all resources
  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
    Component   = "LandingZone"
    CreatedAt   = timestamp()
  }

  # Organizational Unit names and descriptions
  organizational_units = {
    security = {
      name        = "Security"
      description = "Security and compliance accounts"
    }
    infrastructure = {
      name        = "Infrastructure"
      description = "Shared services and networking accounts"
    }
    workloads = {
      name        = "Workloads"
      description = "Application and workload accounts"
    }
    sandbox = {
      name        = "Sandbox"
      description = "Development and testing accounts"
    }
  }

  # SSO Permission Sets with policies
  permission_sets = {
    administrator = {
      name             = "Administrator"
      description      = "Full administrator access"
      session_duration = "PT8H"
      policy_arn       = "arn:aws:iam::aws:policy/AdministratorAccess"
    }
    developer = {
      name             = "Developer"
      description      = "Developer access with limited permissions"
      session_duration = "PT8H"
      policy_arn       = "arn:aws:iam::aws:policy/PowerUserAccess"
    }
    readonly = {
      name             = "ReadOnly"
      description      = "Read-only access"
      session_duration = "PT8H"
      policy_arn       = "arn:aws:iam::aws:policy/ReadOnlyAccess"
    }
  }

  # Feature flags for optional services
  security_services_enabled = {
    guardduty     = var.enable_guardduty
    security_hub  = var.enable_security_hub
    macie         = var.enable_macie
    config_rules  = var.enable_config_rules
  }

  # CloudTrail configuration
  cloudtrail_config = {
    enabled                      = true
    is_multi_region_trail        = var.enable_multi_region_trail
    include_global_service_events = var.enable_global_service_events
    enable_log_file_validation  = true
    s3_data_events              = var.enable_s3_data_events
    lambda_data_events          = var.enable_lambda_data_events
  }

  # SNS Topics
  sns_topics = {
    landing_zone = "${var.project_name}-landing-zone-alerts"
    security     = "${var.project_name}-security-alerts"
    compliance   = "${var.project_name}-compliance-alerts"
  }

  # CloudWatch configuration
  cloudwatch_config = {
    log_retention_days = var.log_retention_days
    dashboards_enabled = true
    alarms_enabled     = true
  }

  # Naming conventions
  resource_prefix = "${var.project_name}"
  resource_suffix = "${var.environment}"
}
