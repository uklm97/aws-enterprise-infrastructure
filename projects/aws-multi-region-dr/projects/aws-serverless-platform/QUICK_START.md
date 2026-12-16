# Quick Start Guide - AWS Serverless Platform

Get up and running with the AWS Serverless Platform in 5 minutes.

## Prerequisites

- AWS Account with appropriate permissions
- AWS CLI configured (`aws configure`)
- Terraform >= 1.0
- Python 3.8+
- Git

## 1. Clone & Setup (1 minute)

```bash
# Clone repository
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd projects/aws-serverless-platform

# Create Python virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## 2. Configure Deployment (1 minute)

```bash
# Set environment variables
export AWS_REGION=us-east-1
export ENVIRONMENT=dev
export PROJECT_NAME=aws-serverless-platform
export NOTIFICATION_EMAIL=admin@example.com
```

## 3. Deploy Infrastructure (2 minutes)

**Option A: Using Terraform**
```bash
cd terraform

# Initialize Terraform
terraform init

# Create tfvars file
cat > terraform.tfvars << EOF
aws_region = "us-east-1"
environment = "dev"
project_name = "aws-serverless-platform"
notification_email = "admin@example.com"
alert_email = "alerts@example.com"
EOF

# Plan and apply
terraform plan
terraform apply
```

**Option B: Using Deployment Script**
```bash
chmod +x scripts/deploy_serverless.sh
./scripts/deploy_serverless.sh \
  --environment dev \
  --region us-east-1 \
  --notification-email admin@example.com
```

## 4. Verify Deployment (1 minute)

```bash
# Check Lambda functions
aws lambda list-functions --region us-east-1

# Get API Gateway URL (if deployed)
aws apigateway get-rest-apis --region us-east-1

# Check DynamoDB tables
aws dynamodb list-tables --region us-east-1
```

## 5. Test the Platform

### Test API Gateway
```bash
API_ENDPOINT=$(terraform output -raw api_gateway_url)
curl -X POST $API_ENDPOINT/orders \
  -H "Content-Type: application/json" \
  -d '{"order_id": "test-123", "status": "processing"}'
```

### Test Lambda Function
```bash
aws lambda invoke \
  --function-name aws-serverless-platform-order-processor \
  --payload '{"order": {"order_id": "test-123"}}' \
  --region us-east-1 \
  /tmp/response.json

cat /tmp/response.json
```

### Check CloudWatch Logs
```bash
aws logs tail /aws/lambda/aws-serverless-platform --follow --region us-east-1
```

## Common Commands

```bash
# View Terraform outputs
terraform output

# View specific output
terraform output -raw api_gateway_url

# View all deployed resources
terraform show

# Destroy infrastructure
terraform destroy

# Update Python dependencies
pip install -r requirements.txt --upgrade

# Run tests
pytest tests/ -v

# Run tests with coverage
pytest tests/ --cov=python --cov-report=html
```

## Next Steps

1. **Monitor** - Set up CloudWatch dashboards (see MONITORING_GUIDE.md)
2. **Configure Notifications** - Set up SNS email subscriptions
3. **Add Lambda Code** - Deploy your own Lambda functions
4. **Configure Automation** - Set up CI/CD pipeline
5. **Review Security** - Check SECURITY_GUIDE.md

## Troubleshooting

| Issue | Solution |
|-------|----------|
| AWS CLI not configured | Run `aws configure` with your credentials |
| Terraform state conflicts | Delete `terraform.tfstate` and re-run `terraform apply` |
| Lambda timeout | Increase timeout in Terraform variables |
| DynamoDB throttling | Increase capacity units or use on-demand billing |
| Email not received | Confirm SNS subscription in email |

## Costs

Estimated monthly costs (dev environment):
- **Lambda**: ~$0.20/million invocations
- **DynamoDB**: ~$1.25/million writes (on-demand)
- **SQS**: ~$0.40/million requests
- **SNS**: ~$0.50/million notifications
- **API Gateway**: ~$3.50/million requests

**Total**: ~$5-10/month for typical dev usage

## Support

- Documentation: See other .md files in this directory
- Issues: Create GitHub issue with details
- Questions: Check troubleshooting section

---

**Next**: Read [LOCAL_TESTING_GUIDE.md](LOCAL_TESTING_GUIDE.md) to test without AWS deployment
