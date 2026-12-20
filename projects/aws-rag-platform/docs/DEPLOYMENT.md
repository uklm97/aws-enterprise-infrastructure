# Deployment Guide

## Local Development Setup

### Prerequisites
- Python 3.8+
- pip or poetry
- Virtual environment tool (venv)
- AWS CLI configured
- Git

### Installation Steps

1. **Clone and navigate to project**
```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd projects/aws-rag-platform
```

2. **Create virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
pip install -e .  # Install package in development mode
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your settings
```

5. **Run tests to verify installation**
```bash
pytest tests/ -v
```

## AWS Deployment with Terraform

### Prerequisites for Terraform Deployment
- Terraform >= 1.0
- AWS CLI configured with appropriate credentials
- AWS Account with permissions to create S3, IAM, CloudWatch resources

### Terraform Setup

1. **Initialize Terraform**
```bash
cd terraform
terraform init
```

2. **Review deployment configuration**
```bash
cp terraform.tfvars.example terraform.tfvars
# Edit terraform.tfvars with your settings
```

3. **Plan deployment**
```bash
terraform plan -var-file=terraform.tfvars
```

4. **Apply configuration**
```bash
terraform apply -var-file=terraform.tfvars
```

### Terraform Outputs

After successful deployment:
```bash
terraform output documents_bucket_name
terraform output artifacts_bucket_name
terraform output log_group_name
terraform output rag_platform_role_arn
```

## Production Deployment

### Pre-Deployment Checklist

- [ ] All tests passing locally (`pytest tests/ -v`)
- [ ] Environment configuration reviewed and validated
- [ ] AWS credentials and permissions verified
- [ ] Infrastructure requirements documented
- [ ] Backup strategy in place for S3 buckets
- [ ] CloudWatch monitoring configured
- [ ] VPC and security groups configured

### Deployment Steps

1. **Prepare production configuration**
```bash
# Create production environment file
cp .env.example .env.prod
# Configure for production: dev -> prod
```

2. **Deploy infrastructure with Terraform**
```bash
cd terraform
terraform apply \
  -var="environment=prod" \
  -var="log_retention_days=90" \
  -var-file=terraform.tfvars
```

3. **Deploy application**
```bash
# Using Lambda (optional)
zip -r rag-platform.zip python/
aws lambda create-function \
  --function-name rag-platform \
  --runtime python3.11 \
  --handler lambda_handler.handler \
  --role <role-arn> \
  --zip-file fileb://rag-platform.zip

# Or deploy to EC2/ECS (custom deployment)
```

4. **Verify deployment**
```python
from python.config import RAGConfig
from python.orchestrator import RAGOrchestrator

config = RAGConfig.from_env()  # Load from environment
rag = RAGOrchestrator(config)
health = rag.health_check()
print(health)
```

## Monitoring and Maintenance

### CloudWatch Monitoring

View metrics and logs in CloudWatch:
- Log Group: `/aws/rag-platform/{environment}`
- Metrics Namespace: `RAG-Platform`
- Key Metrics: QueriesProcessed, DocumentsRetrieved, ErrorRate

### Scaling Considerations

#### Horizontal Scaling
- Stateless orchestrator design supports multiple instances
- Use load balancer to distribute requests
- Multiple vector store replicas for HA

#### Vertical Scaling
- Upgrade LLM models as needed
- Increase chunk size for better context
- Optimize batch processing size

### Troubleshooting

#### AWS Credential Issues
```bash
# Verify credentials
aws sts get-caller-identity

# Configure new credentials
aws configure
```

#### S3 Access Problems
```bash
# Check bucket permissions
aws s3 ls s3://your-bucket-name/

# Fix IAM policy if needed
# See terraform/main.tf for policy examples
```

#### Vector Store Connectivity
```bash
# Check if connection is working
python -c "from python.retriever import DocumentRetriever; \
           r = DocumentRetriever(); print('OK')"
```

## Backup and Recovery

### S3 Bucket Backups
```bash
# Enable versioning (already done by Terraform)
# Lifecycle policies for cost optimization

# Manual backup
aws s3 sync s3://rag-documents/ ./local-backup/ \
  --region us-east-1
```

### Database Backups
- Vector store: Use provider's native backup tools
- Configuration: Version control in Git

## Security Best Practices

1. **Credentials Management**
   - Use IAM roles, not static credentials
   - Rotate access keys regularly
   - Use AWS Secrets Manager for sensitive data

2. **Encryption**
   - Enable S3 server-side encryption
   - Use TLS for in-transit encryption
   - Encrypt vector store connections

3. **Access Control**
   - Apply least privilege principle
   - Use VPC endpoints for AWS services
   - Enable VPC Flow Logs

4. **Logging**
   - Enable CloudTrail for API calls
   - Use structured JSON logging
   - Regular log analysis

## Cost Optimization

### Recommendations
1. Use S3 lifecycle policies for old documents
2. Configure CloudWatch log retention (default 30 days)
3. Use on-demand pricing for Bedrock
4. Optimize chunk size to reduce storage

### Cost Estimation
```
Bedrock: $3-25 per 1M tokens
S3: $0.023 per GB/month
CloudWatch: $0.50 per 1M API calls
```
