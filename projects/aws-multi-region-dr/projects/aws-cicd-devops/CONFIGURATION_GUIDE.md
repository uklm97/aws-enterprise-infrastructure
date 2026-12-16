# Configuration Guide

## Terraform Variables

### Required Variables

```hcl
# AWS Configuration
aws_region      = "us-east-1"
project_name    = "my-cicd-project"
environment     = "production"

# Source Configuration
source_provider      = "CodeCommit"      # CodeCommit, GitHub, S3
source_repository    = "my-app-repo"
source_branch        = "main"
```

### Optional Variables

```hcl
# Build Configuration
build_compute_type   = "BUILD_GENERAL1_SMALL"
build_image          = "aws/codebuild/amazonlinux2-x86_64-standard:3.0"
build_timeout        = 60                # Minutes
buildspec_file       = "buildspec.yml"

# Test Configuration  
test_compute_type    = "BUILD_GENERAL1_SMALL"
test_image           = "aws/codebuild/amazonlinux2-x86_64-standard:3.0"
test_timeout         = 30                # Minutes
test_buildspec_file  = "test-buildspec.yml"

# Feature Flags
create_build_project    = true
create_test_project     = true
create_codedeploy_app   = true
create_pipeline         = true
create_alarms           = true
```

### Advanced Configuration

```hcl
# GitHub Configuration (if using GitHub)
source_provider = "GitHub"
github_owner    = "your-org"
github_repo     = "your-repo"
github_token    = "ghp_xxxxxxxxxxxx"

# Environment Variables for Builds
build_environment_variables = {
  NODE_ENV  = "production"
  BUILD_ENV = "ci"
  DEBUG     = "false"
}

# Deployment Configuration
codedeploy_compute_platform = "Server"  # Server, Lambda, ECS
codedeploy_config_name      = "CodeDeployDefault.OneAtATime"
auto_rollback_enabled       = true
auto_rollback_events        = ["DEPLOYMENT_FAILURE"]

# Logging
log_retention_days = 30

# Tags
additional_tags = {
  Owner      = "DevOps Team"
  CostCenter = "Engineering"
  Project    = "CI/CD Platform"
}
```

## Buildspec Configuration

### Python Project Example

```yaml
version: 0.2

phases:
  pre_build:
    commands:
      - pip install -r requirements.txt
      - pip install pytest pytest-cov
  build:
    commands:
      - pytest tests/ --cov=src --cov-report=xml
      - flake8 src/
  post_build:
    commands:
      - echo "Build completed"

artifacts:
  files:
    - '**/*'
  exclude:
    - '.git/**/*'
    - 'tests/**/*'
    - '__pycache__/**/*'
```

### Docker Build Example

```yaml
version: 0.2

phases:
  pre_build:
    commands:
      - aws ecr get-login-password | docker login --username AWS --password-stdin $AWS_ACCOUNT_ID.dkr.ecr.$AWS_DEFAULT_REGION.amazonaws.com
  build:
    commands:
      - docker build -t my-app:latest .
      - docker tag my-app:latest $AWS_ACCOUNT_ID.dkr.ecr.$AWS_DEFAULT_REGION.amazonaws.com/my-app:latest
  post_build:
    commands:
      - docker push $AWS_ACCOUNT_ID.dkr.ecr.$AWS_DEFAULT_REGION.amazonaws.com/my-app:latest

artifacts:
  files:
    - imagedefinitions.json
```

## Environment-Specific Configuration

### Development

```hcl
environment             = "dev"
build_compute_type      = "BUILD_GENERAL1_SMALL"
log_retention_days      = 7
create_codedeploy_app   = false
create_alarms           = false
```

### Staging

```hcl
environment             = "staging"
build_compute_type      = "BUILD_GENERAL1_MEDIUM"
log_retention_days      = 30
create_codedeploy_app   = true
create_alarms           = true
```

### Production

```hcl
environment             = "production"
build_compute_type      = "BUILD_GENERAL1_LARGE"
log_retention_days      = 90
create_codedeploy_app   = true
create_alarms           = true
auto_rollback_enabled   = true
```

## Cost Optimization Configuration

```hcl
# Small project (cost-optimized)
build_compute_type      = "BUILD_GENERAL1_SMALL"
log_retention_days      = 7
create_codedeploy_app   = false

# Large project (performance-optimized)
build_compute_type      = "BUILD_GENERAL1_2XLARGE"
log_retention_days      = 90
auto_rollback_enabled   = true
```

## Security Configuration

```bash
# Store secrets in AWS Secrets Manager
aws secretsmanager create-secret --name cicd/github-token --secret-string "ghp_xxxx"

# Reference in buildspec
aws secretsmanager get-secret-value --secret-id cicd/github-token

# Use parameter store
aws ssm put-parameter --name /cicd/github-token --value "ghp_xxxx" --type SecureString
```

## IAM Policy Customization

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject"
      ],
      "Resource": "arn:aws:s3:::my-bucket/*"
    }
  ]
}
```

## Monitoring Configuration

```bash
# SNS Topic for Notifications
export ALARM_TOPIC="arn:aws:sns:us-east-1:123456789:cicd-alerts"

# CloudWatch Alarm Thresholds
- Pipeline failures: Trigger > 0
- Build duration: Trigger > 30 minutes
- Deployment errors: Trigger > 0
```

---

See [DEPLOY_STEPS.md](./DEPLOY_STEPS.md) for deployment.
