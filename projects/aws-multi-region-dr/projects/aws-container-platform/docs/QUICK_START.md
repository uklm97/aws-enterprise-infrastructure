# 🚀 Quick Start Guide - AWS Container & Kubernetes Platform

## Prerequisites

### Required Tools
- **AWS CLI v2** - AWS command-line interface
- **kubectl v1.27+** - Kubernetes CLI
- **Helm v3.0+** - Kubernetes package manager
- **Terraform v1.0+** - Infrastructure as Code
- **Python 3.8+** - For automation scripts
- **Docker** - For container operations
- **AWS Account** - With appropriate IAM permissions

### AWS Permissions Required
- EKS cluster creation and management
- EC2 instance management
- IAM role and policy management
- VPC and subnet management
- ECR repository management
- CloudWatch logs and alarms
- KMS key management

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/your-org/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-container-platform
```

### 2. Install Dependencies

```bash
# Install Python dependencies
pip install -r requirements.txt

# Install development dependencies (for testing)
pip install -r requirements-dev.txt

# Install Helm charts dependencies
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
```

### 3. Configure AWS Credentials

```bash
# Option 1: AWS CLI configuration
aws configure

# Option 2: Environment variables
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-east-1
```

## Deployment

### Using Terraform

```bash
cd terraform

# Initialize Terraform
terraform init

# Create a terraform.tfvars file
cat > terraform.tfvars <<EOF
aws_region           = "us-east-1"
cluster_name         = "my-eks-cluster"
kubernetes_version   = "1.27"
environment          = "production"
node_desired_size    = 3
EOF

# Plan the deployment
terraform plan -out=tfplan

# Apply the deployment
terraform apply tfplan

# Save the outputs
terraform output -json > cluster-outputs.json
```

### Using Python Scripts

```bash
# Update kubeconfig
python python/eks_management/cluster_manager.py

# Create ECR repositories
python python/container_registry/ecr_manager.py

# Setup monitoring
python python/monitoring/prometheus_manager.py
```

## Verification

### 1. Verify EKS Cluster

```bash
# Update kubeconfig
aws eks update-kubeconfig --region us-east-1 --name my-eks-cluster

# Check cluster status
kubectl cluster-info
kubectl get nodes
kubectl get namespaces
```

### 2. Verify ECR Repositories

```bash
# List repositories
aws ecr describe-repositories --region us-east-1
```

### 3. Verify Monitoring

```bash
# Check monitoring namespace
kubectl get pods -n monitoring

# Access Grafana dashboard
kubectl port-forward -n monitoring svc/prometheus-operator-grafana 3000:80
# Access at http://localhost:3000
```

## Common Tasks

### Deploy an Application

```python
from python.container_orchestration import KubernetesManager

k8s = KubernetesManager()

deployment_config = {
    'name': 'my-app',
    'replicas': 3,
    'labels': {'app': 'my-app'},
    'containers': [
        {
            'name': 'my-app-container',
            'image': 'my-registry/my-app:v1.0.0',
            'ports': [{'port': 8080}],
            'requests': {'cpu': '100m', 'memory': '128Mi'},
            'limits': {'cpu': '500m', 'memory': '512Mi'}
        }
    ]
}

k8s.deploy_application('default', deployment_config)
```

### Push Docker Image to ECR

```bash
# Get authorization token
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin account-id.dkr.ecr.us-east-1.amazonaws.com

# Tag and push image
docker tag my-app:latest account-id.dkr.ecr.us-east-1.amazonaws.com/my-app:latest
docker push account-id.dkr.ecr.us-east-1.amazonaws.com/my-app:latest
```

### Scale Deployment

```bash
# Using kubectl
kubectl scale deployment my-app --replicas=5 -n default

# Using Python
k8s.scale_deployment('default', 'my-app', 5)
```

## Cleanup

```bash
cd terraform

# Destroy all resources
terraform destroy
```

## Troubleshooting

### Cluster Creation Fails
- Check IAM permissions
- Verify VPC and subnet configuration
- Review CloudWatch logs

### kubectl Connection Issues
- Update kubeconfig: `aws eks update-kubeconfig --name my-cluster`
- Check cluster endpoint and certificate

### Application Deployment Issues
- Check image availability in ECR
- Verify resource quotas
- Check pod events: `kubectl describe pod <pod-name>`

## Next Steps

1. Review [Architecture Guide](ARCHITECTURE.md)
2. Configure [Monitoring](docs/SECURITY_HARDENING_GUIDE.md)
3. Set up [CI/CD Pipeline](docs/DEPLOYMENT_GUIDE.md)
4. Review [Security Best Practices](docs/SECURITY_HARDENING_GUIDE.md)

## Support

For issues and questions:
- Check the [Troubleshooting Guide](docs/TROUBLESHOOTING.md)
- Review AWS EKS Documentation
- Check CloudWatch logs and events
