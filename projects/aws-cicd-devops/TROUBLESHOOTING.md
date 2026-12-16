# Troubleshooting Guide

## Pipeline Errors

**Pipeline Fails Immediately**
```bash
aws codepipeline get-pipeline-state --name my-cicd-project
aws logs tail /aws/codepipeline/my-cicd-project --follow

# Check: buildspec.yml, S3 bucket, IAM permissions
```

**Pipeline Stuck in Running**
```bash
aws codepipeline stop-pipeline-execution \
  --pipeline-name my-cicd-project \
  --pipeline-execution-id <id> \
  --abandon
```

## Build Errors

**"Build service role does not exist"**
```bash
aws iam create-role \
  --role-name my-cicd-project-build-role \
  --assume-role-policy-document file://trust-policy.json
```

**Build Timeout**
```bash
# Increase timeout
build_timeout = 120  # minutes

# Or optimize:
# - Enable caching
# - Use larger instance
# - Reduce scope
```

**Docker Permission Error**
```bash
# Enable privileged mode
build_privileged_mode = true
```

**"No space left on device"**
```bash
# Use larger instance
build_compute_type = "BUILD_GENERAL1_LARGE"

# Or clean artifacts
rm -rf build/ dist/
```

## Deployment Errors

**"No instances found"**
```bash
# Check deployment group
aws codedeploy list-deployment-groups \
  --application-name my-app

# Verify instance tags
aws ec2 describe-instances \
  --filters "Name=tag:Environment,Values=production"
```

**CodeDeploy Agent Fails**
```bash
# Check agent on instance
sudo systemctl status codedeploy-agent
sudo systemctl restart codedeploy-agent

# View logs
tail -f /var/log/codedeploy-agent/codedeploy-agent.log
```

**Permission Error During Deploy**
```bash
# Check EC2 IAM role
aws ec2 describe-instances --instance-ids i-xxxxx

# Attach policy
aws iam attach-role-policy \
  --role-name EC2InstanceRole \
  --policy-arn arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess
```

## Authentication Issues

**GitHub Token Expired**
```bash
# Generate new token
# GitHub Settings → Personal access tokens

# Update in Terraform
github_token = "ghp_newtoken"
terraform apply
```

**AWS Credentials Expired**
```bash
aws configure
# or
export AWS_ACCESS_KEY_ID=new_key
export AWS_SECRET_ACCESS_KEY=new_secret
```

**CodeCommit Connection Fails**
```bash
aws codecommit get-repository --repository-name my-repo
git config --global credential.helper 'aws codecommit credential-helper'
```

## S3 Issues

**Bucket Already Exists**
```bash
# Use different project name
# Or check existing bucket
aws s3 ls | grep pipeline-artifacts
```

**Artifact Upload Fails**
```bash
aws s3api get-bucket-acl --bucket my-bucket
aws s3api get-bucket-cors --bucket my-bucket
aws s3api head-bucket --bucket my-bucket
```

## Terraform Issues

**"error validating provider credentials"**
```bash
aws sts get-caller-identity
export AWS_DEFAULT_REGION=us-east-1
terraform plan
```

**"InvalidInputException"**
```bash
# Validate buildspec
python -c "import yaml; yaml.safe_load(open('buildspec.yml'))"

# Check file exists
ls buildspec.yml
```

**"IAM role missing permission"**
```bash
aws iam put-role-policy --role-name <role> \
  --policy-name <name> --policy-document file://policy.json
```

## Logging Issues

**Logs Not Appearing in CloudWatch**
```bash
aws logs describe-log-groups --log-group-name-prefix /aws/codebuild

# Check IAM permissions:
# - logs:CreateLogGroup
# - logs:CreateLogStream
# - logs:PutLogEvents
```

**Alarms Not Triggering**
```bash
aws cloudwatch describe-alarms --alarm-names my-alarm
aws sns list-subscriptions-by-topic --topic-arn <arn>

# Test alarm
aws cloudwatch set-alarm-state \
  --alarm-name my-alarm \
  --state-value ALARM \
  --state-reason "Test"
```

## Debug Commands

```bash
# Pipeline state
aws codepipeline get-pipeline-state --name my-pipeline | jq .

# Build logs
aws logs tail /aws/codebuild/my-project --lines 100

# List projects
aws codebuild list-projects

# Validate Terraform
terraform plan | grep -i error

# Test Python
python -m py_compile python/**/*.py

# Test AWS access
aws sts get-caller-identity
```

## Performance Tuning

**Slow Builds**
- Enable caching
- Reduce dependencies
- Use larger instance
- Parallelize tests: `pytest -n auto`

**Slow Pipeline**
- Check CloudWatch metrics
- Optimize buildspec
- Use parallel stages
- Consider Spot instances

## Health Check

```bash
# Pipeline
aws codepipeline get-pipeline-state --name my-pipeline

# Build
aws codebuild batch-get-projects --names my-project-build

# Deployment
aws codedeploy list-deployment-groups --application-name my-app

# S3
aws s3api head-bucket --bucket my-bucket

# IAM
aws iam get-role --role-name my-role

# Logs
aws logs describe-log-groups --log-group-name-prefix /aws/
```

---

See [README.md](./README.md) or contact AWS Support for help.
