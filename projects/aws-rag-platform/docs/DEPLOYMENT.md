# Deployment Guide

## Local Development

### Prerequisites
- Python 3.8+
- pip

### Setup

```bash
# Clone repository
cd aws-rag-platform

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -e .

# Configure environment
cp .env.example .env
# Edit .env with your settings
```

### Run Tests

```bash
# All tests
pytest tests/ -v

# Unit tests only
pytest tests/unit/ -v

# With coverage
pytest tests/ --cov=python --cov-report=html
```

### Run Example

```bash
python examples/basic_example.py
```

## AWS Deployment

### Prerequisites
- AWS Account
- AWS CLI configured
- Terraform installed

### Environment Setup

```bash
export AWS_REGION=us-east-1
export ENVIRONMENT=prod
```

### Deploy

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

## Docker Deployment

```bash
# Build image
docker build -t financial-rag:latest .

# Run container
docker run -e AWS_REGION=us-east-1 financial-rag:latest
```

## Monitoring

CloudWatch logs: `/aws/lambda/financial-rag`
Metrics: Custom metrics via CloudWatch

## Troubleshooting

### Import errors
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)/python"
```

### AWS credential errors
```bash
aws configure
```

### Test failures
```bash
pytest tests/ -v --tb=long
```
