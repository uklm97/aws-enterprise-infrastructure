# AWS Deployment Guide

## Prerequisites

```bash
✓ AWS CLI configured
✓ Python 3.8+ installed
✓ Terraform 1.0+ installed
✓ Docker installed
✓ Git configured
```

## Phase 1: Preparation

```bash
# Clone repository
git clone https://github.com/your-org/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-cicd-devops

# Configure AWS
aws configure

# Install dependencies
pip install -r requirements.txt
```

## Phase 2: Configuration

```bash
cd terraform

# Create configuration file
cat > terraform.tfvars << EOF
aws_region           = "us-east-1"
project_name         = "my-cicd-project"
environment          = "production"
source_provider      = "CodeCommit"
source_repository    = "my-app-repo"
source_branch        = "main"
create_build_project = true
create_test_project  = true
EOF
```

## Phase 3: Validation

```bash
# Validate Terraform
terraform validate
terraform plan -out=tfplan

# Test Python code
pytest tests/ -v --cov=python
flake8 python/ --max-line-length=120
```

## Phase 4: Deployment

```bash
# Initialize and apply
terraform init
terraform apply tfplan

# Save outputs
terraform output > deployment_outputs.txt
```

## Phase 5: Verification

```bash
# Get pipeline name
PIPELINE=$(terraform output -raw pipeline_name)

# Check pipeline
aws codepipeline get-pipeline --name $PIPELINE

# Trigger manual execution
aws codepipeline start-pipeline-execution --name $PIPELINE

# Monitor status
aws codepipeline get-pipeline-state --name $PIPELINE | jq '.stageStates[]'
```

## Phase 6: Post-Deployment

### Setup Source Repository

```bash
# Create CodeCommit repository
aws codecommit create-repository \
  --repository-name my-app-repo

# Push initial code
git push origin main
```

### Create Buildspec

```bash
# In your repository root
cat > buildspec.yml << 'EOF'
version: 0.2
phases:
  build:
    commands:
      - npm install
      - npm run build
artifacts:
  files:
    - '**/*'
EOF
```

## Phase 7: Pipeline Execution

```bash
# Monitor build
BUILD=$(aws codebuild list-builds-for-project \
  --project-name my-cicd-project-build \
  --sort-order DESCENDING | jq -r '.ids[0]')

aws codebuild batch-get-builds --ids $BUILD | \
  jq '.builds[0] | {status,currentPhase}'
```

## Troubleshooting

**Terraform Fails**
```bash
# Check credentials
aws sts get-caller-identity

# Validate S3 naming
aws s3 ls | grep pipeline-artifacts
```

**Pipeline Fails**
```bash
# Check logs
aws logs tail /aws/codepipeline/my-cicd-project --follow

# Review recent executions
aws codepipeline list-pipeline-executions \
  --pipeline-name my-cicd-project --max-results 5
```

**Build Fails**
```bash
# Check build logs
aws logs tail /aws/codebuild/my-cicd-project-build --follow

# Get build details
aws codebuild batch-get-builds --ids <build-id> | jq '.builds[0]'
```

## Cleanup

```bash
# Remove all resources
terraform destroy

# Or manually
aws codepipeline delete-pipeline --name my-cicd-project
aws codebuild delete-project --name my-cicd-project-build
aws codedeploy delete-application --application-name my-cicd-project
```

## Success Checklist

✓ Pipeline created
✓ Build project configured
✓ S3 buckets created
✓ CloudWatch logs active
✓ First execution succeeded
✓ Artifacts in S3

---

See [CONFIGURATION_GUIDE.md](./CONFIGURATION_GUIDE.md) for advanced settings.
