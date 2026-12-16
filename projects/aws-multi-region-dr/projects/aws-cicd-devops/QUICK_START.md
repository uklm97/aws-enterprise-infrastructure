# AWS CI/CD & DevOps Platform - Quick Start Guide

Get up and running with the AWS CI/CD & DevOps Platform in 5 minutes!

## Prerequisites

Ensure you have the following installed:

```bash
# Check versions
aws --version          # AWS CLI v2.x
python --version       # Python 3.8+
terraform --version    # Terraform 1.0+
docker --version       # Docker 20.x+ (for local container tests)
git --version         # Git 2.x+
```

## 1. Setup (2 minutes)

### Clone Repository
```bash
cd ~/projects
git clone https://github.com/your-org/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-cicd-devops
```

### Install Dependencies
```bash
# Install Python dependencies
pip install -r requirements.txt

# Install additional tools for local testing (optional)
pip install pytest pytest-cov bandit safety semgrep
```

### Configure AWS Credentials
```bash
# Configure AWS CLI
aws configure

# Or use environment variables
export AWS_ACCESS_KEY_ID=your_key_id
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-east-1
```

## 2. Local Testing (2 minutes)

### Run Local Tests
```bash
# Run all tests (mocked, no AWS calls)
cd tests
pytest -v

# Run specific test module
pytest test_pipeline_manager.py -v

# Run with coverage report
pytest --cov=python --cov-report=html
```

### Verify Code Quality
```bash
# Python style checks
flake8 python/ --max-line-length=120

# Security scanning
bandit -r python/ -v
```

## 3. Deploy to AWS (1-2 minutes)

### Option A: Terraform Deployment (Recommended)

```bash
# Navigate to terraform directory
cd terraform

# Initialize Terraform
terraform init

# Create terraform.tfvars with your configuration
cat > terraform.tfvars << EOF
aws_region          = "us-east-1"
project_name        = "my-cicd-project"
environment         = "production"
source_provider     = "CodeCommit"
source_repository   = "my-app-repo"
source_branch       = "main"
create_build_project = true
create_test_project  = true
create_codedeploy_app = true
create_pipeline      = true
EOF

# Plan deployment
terraform plan

# Apply deployment
terraform apply

# View outputs
terraform output
```

### Option B: CloudFormation Deployment

```bash
# Navigate to cloudformation directory
cd cloudformation

# Deploy stack
./deploy_cicd.sh \
  --source-repo my-app-repo \
  --region us-east-1 \
  --project-name my-cicd-project

# Monitor stack creation
aws cloudformation wait stack-create-complete \
  --stack-name my-cicd-project-production \
  --region us-east-1
```

### Option C: Automated Deployment Script

```bash
# Using the provided deployment script
cd scripts
./deploy_cicd.sh \
  --method terraform \
  --source-repo my-app-repo \
  --source-branch main \
  --region us-east-1 \
  --project-name my-cicd-project
```

## 4. Verify Deployment

### Check AWS Console
```bash
# View CodePipeline
aws codepipeline get-pipeline \
  --name my-cicd-project \
  --region us-east-1

# View CodeBuild project
aws codebuild batch-get-projects \
  --names my-cicd-project-build \
  --region us-east-1

# View CodeDeploy application
aws codedeploy get-application \
  --application-name my-cicd-project \
  --region us-east-1
```

### Monitor First Execution
```bash
# Start pipeline execution
aws codepipeline start-pipeline-execution \
  --name my-cicd-project

# Monitor pipeline status
aws codepipeline get-pipeline-state \
  --name my-cicd-project | jq '.stageStates[]'
```

## 5. Next Steps

### View Documentation
- **[ARCHITECTURE.md](./ARCHITECTURE.md)** - System design and data flow
- **[LOCAL_TESTING_GUIDE.md](./LOCAL_TESTING_GUIDE.md)** - Detailed local testing procedures
- **[DEPLOY_STEPS.md](./DEPLOY_STEPS.md)** - Complete deployment walkthrough
- **[CONFIGURATION_GUIDE.md](./CONFIGURATION_GUIDE.md)** - All configuration options

### Common Tasks

#### Trigger Pipeline Manually
```bash
aws codepipeline start-pipeline-execution \
  --name my-cicd-project \
  --region us-east-1
```

#### View Build Logs
```bash
aws codebuild batch-get-builds \
  --ids <build-id> \
  --region us-east-1 | jq '.builds[0].logs'
```

#### Update Pipeline Configuration
```bash
cd terraform
# Edit terraform.tfvars
terraform plan
terraform apply
```

#### Clean Up Resources
```bash
# Using Terraform
cd terraform
terraform destroy

# Using CloudFormation
aws cloudformation delete-stack \
  --stack-name my-cicd-project-production \
  --region us-east-1
```

## Troubleshooting

### Issue: AWS Credentials Not Found
```bash
# Solution: Configure AWS CLI
aws configure

# Or set environment variables
export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret
```

### Issue: Terraform Initialization Fails
```bash
# Solution: Check AWS region
export AWS_DEFAULT_REGION=us-east-1

# Reinitialize Terraform
cd terraform
rm -rf .terraform
terraform init
```

### Issue: Pipeline Creation Fails
```bash
# Check CloudWatch logs
aws logs tail /aws/codepipeline/my-cicd-project --follow

# Review recent pipeline executions
aws codepipeline list-pipeline-executions \
  --pipeline-name my-cicd-project
```

## Getting Help

- **[TROUBLESHOOTING.md](./TROUBLESHOOTING.md)** - Common issues and solutions
- **[README.md](./README.md)** - Project overview and features
- AWS Documentation: https://docs.aws.amazon.com/codepipeline/
- GitHub Issues: Report bugs and request features

## What You've Accomplished

✅ Set up AWS credentials
✅ Installed dependencies
✅ Ran local tests
✅ Deployed CI/CD infrastructure
✅ Verified deployment
✅ Ready to trigger your first pipeline!

---

**Next:** Read [ARCHITECTURE.md](./ARCHITECTURE.md) to understand the system design or [DEPLOY_STEPS.md](./DEPLOY_STEPS.md) for detailed deployment instructions.
