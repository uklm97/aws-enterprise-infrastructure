# Deployment Guide - AWS Security & Compliance Framework

## Prerequisites

- Python 3.8+
- AWS Account with appropriate IAM permissions
- pip for package management
- AWS CLI (optional)

## Installation

### Local
```bash
git clone <repo>
cd aws-security-compliance
pip install -r requirements.txt
pytest tests/ -v  # Verify
```

### Docker
```bash
docker build -t security-compliance:1.0 .
docker run -e AWS_REGION=us-east-1 security-compliance:1.0
```

### AWS Credentials
```bash
# Option 1: AWS CLI
aws configure

# Option 2: Environment Variables
export AWS_ACCESS_KEY_ID=YOUR_KEY
export AWS_SECRET_ACCESS_KEY=YOUR_SECRET
export AWS_DEFAULT_REGION=us-east-1

# Option 3: IAM Role (EC2/Lambda)
# Automatically uses attached role
```

## IAM Permissions Required

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "securityhub:*",
                "guardduty:*",
                "config:*",
                "secretsmanager:*",
                "ec2:Describe*",
                "ec2:Authorize*",
                "logs:*"
            ],
            "Resource": "*"
        }
    ]
}
```

## Deployment Options

### Option 1: EC2 Instance
```bash
#!/bin/bash
sudo yum install python3 python3-pip git
git clone <repo>
cd aws-security-compliance
pip install -r requirements.txt
python main.py
```

### Option 2: Lambda Function
```bash
zip -r lambda.zip python/ requirements.txt
aws lambda create-function \
    --function-name security-compliance \
    --runtime python3.11 \
    --role arn:aws:iam::ACCOUNT:role/lambda-role \
    --handler index.handler \
    --zip-file fileb://lambda.zip
```

### Option 3: ECS Container
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY python/ ./python/
CMD ["python", "main.py"]
```

### Option 4: Kubernetes
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: security-compliance
spec:
  replicas: 1
  template:
    spec:
      containers:
      - name: compliance
        image: security-compliance:1.0
        env:
        - name: AWS_REGION
          value: us-east-1
```

## Verification

```bash
# Test imports
python -c "from python.security_hub import SecurityHubManager; print('OK')"

# Run tests
pytest tests/ -v

# Test AWS connectivity
python -c "
from python.security_hub import SecurityHubManager
m = SecurityHubManager()
print(m.get_security_score())
"
```

## Monitoring

### CloudWatch Logging
```python
import logging
logging.basicConfig(level=logging.INFO)
```

### Health Checks
```python
def health_check():
    try:
        from python.security_hub import SecurityHubManager
        m = SecurityHubManager()
        return {"status": "healthy"}
    except:
        return {"status": "unhealthy"}
```

## Multi-Region Deployment

```python
regions = ['us-east-1', 'eu-west-1', 'ap-southeast-1']
for region in regions:
    manager = SecurityHubManager(region_name=region)
    manager.enable_security_hub()
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Import errors | Add to PYTHONPATH or reinstall |
| AWS permission errors | Verify IAM policy attached |
| Connection issues | Check AWS credentials and region |
| Test failures | Ensure moto installed: `pip install moto` |

## Security Best Practices

- Use IAM roles instead of access keys
- Rotate credentials regularly
- Enable CloudTrail logging
- Encrypt sensitive data
- Monitor API usage
- Use VPC endpoints for private connectivity

## Performance Tuning

- Use pagination for large results
- Filter data to reduce API calls
- Cache results when appropriate
- Monitor CloudWatch metrics
- Optimize Lambda timeout/memory

## Cost Optimization

- Use on-demand instead of always-running
- Monitor AWS API costs
- Clean up unused resources
- Use caching effectively
- Optimize regional deployments

## Maintenance

```bash
# Update dependencies
pip install -r requirements.txt --upgrade

# Run tests after updates
pytest tests/ -v

# Review logs
tail -f logs/security-compliance.log
```

## Scaling

**Horizontal:** Multiple instances/regions  
**Vertical:** Increase Lambda memory/timeout  
**Data:** Use pagination and filtering
