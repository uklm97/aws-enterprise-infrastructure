# 📦 Deployment Guide

## Pre-Deployment Checklist

- [ ] AWS Account configured
- [ ] IAM permissions verified
- [ ] VPC and subnets created
- [ ] Terraform workspace configured
- [ ] Environment variables set
- [ ] Security groups planned

## Deployment Methods

### Method 1: Terraform Deployment

#### Step 1: Initialize

```bash
cd terraform
terraform init
```

#### Step 2: Plan

```bash
terraform plan -out=tfplan \
  -var="cluster_name=my-cluster" \
  -var="environment=production"
```

#### Step 3: Apply

```bash
terraform apply tfplan
```

#### Step 4: Save Outputs

```bash
terraform output -json > outputs.json
```

### Method 2: Python Script Deployment

#### Deploy EKS Cluster

```python
from python.eks_management import EKSClusterManager

manager = EKSClusterManager(region='us-east-1')

cluster_config = {
    'subnet_ids': ['subnet-12345', 'subnet-67890'],
    'kubernetes_version': '1.27',
    'tags': {'Environment': 'production'}
}

arn = manager.create_cluster('my-cluster', cluster_config)
```

#### Deploy Node Groups

```python
nodegroup_config = {
    'subnet_ids': ['subnet-12345', 'subnet-67890'],
    'instance_types': ['t3.medium'],
    'capacity_type': 'ON_DEMAND',
    'min_size': 1,
    'max_size': 10,
    'desired_size': 3
}

ng_arn = manager.create_nodegroup('my-cluster', 'primary', nodegroup_config)
```

## Post-Deployment Steps

### 1. Configure kubectl

```bash
aws eks update-kubeconfig \
  --region us-east-1 \
  --name my-cluster
```

### 2. Verify Cluster

```bash
kubectl cluster-info
kubectl get nodes
kubectl get pods --all-namespaces
```

### 3. Install Monitoring

```bash
helm repo add prometheus-community \
  https://prometheus-community.github.io/helm-charts
helm repo update

helm install prometheus-operator \
  prometheus-community/kube-prometheus-stack \
  --namespace monitoring \
  --create-namespace
```

### 4. Deploy Applications

```bash
kubectl apply -f kubernetes/
```

## Configuration

### terraform.tfvars

```hcl
aws_region           = "us-east-1"
project_name         = "aws-container-platform"
environment          = "production"
cluster_name         = "prod-cluster"
kubernetes_version   = "1.27"

vpc_cidr             = "10.0.0.0/16"
availability_zones   = ["us-east-1a", "us-east-1b", "us-east-1c"]
private_subnet_cidrs = ["10.0.1.0/24", "10.0.2.0/24", "10.0.3.0/24"]
public_subnet_cidrs  = ["10.0.101.0/24", "10.0.102.0/24", "10.0.103.0/24"]

node_instance_types  = ["t3.medium"]
node_desired_size    = 3
node_min_size        = 1
node_max_size        = 10

ecr_repositories     = ["app", "api", "frontend", "worker"]

install_aws_load_balancer_controller = true
install_cluster_autoscaler           = true
install_metrics_server               = true
```

## Deployment Validation

### Cluster Health

```bash
# Check cluster status
aws eks describe-cluster --name my-cluster

# Check nodes
kubectl get nodes -o wide

# Check system pods
kubectl get pods -n kube-system
```

### Application Deployment

```bash
# Check deployments
kubectl get deployments

# Check pods
kubectl get pods -A

# Check services
kubectl get svc -A
```

### Monitoring

```bash
# Check monitoring stack
kubectl get pods -n monitoring

# Access Grafana
kubectl port-forward -n monitoring svc/prometheus-operator-grafana 3000:80
# Visit http://localhost:3000
```

## Troubleshooting Deployment

### Cluster Creation Failed

```bash
# Check CloudFormation events
aws cloudformation describe-stack-events \
  --stack-name eksctl-my-cluster-cluster

# Check EKS cluster status
aws eks describe-cluster --name my-cluster

# View logs
aws logs tail /aws/eks/my-cluster/cluster --follow
```

### Node Group Issues

```bash
# Check autoscaling group
aws autoscaling describe-auto-scaling-groups \
  --query 'AutoScalingGroups[*].[AutoScalingGroupName,DesiredCapacity,MinSize,MaxSize]'

# Check EC2 instances
aws ec2 describe-instances --filters "Name=tag:aws:eks:cluster-name,Values=my-cluster"
```

### Pod Deployment Issues

```bash
# Check pod events
kubectl describe pod <pod-name>

# Check pod logs
kubectl logs <pod-name>

# Check resource quotas
kubectl describe resourcequota
```

## Scaling

### Scale Node Group

```bash
aws eks update-nodegroup-config \
  --cluster-name my-cluster \
  --nodegroup-name primary \
  --scaling-config minSize=1,maxSize=20,desiredSize=5
```

### Scale Application

```bash
kubectl scale deployment my-app --replicas=10
```

## Backup & Recovery

### Backup Configuration

```bash
# Backup kubeconfig
cp ~/.kube/config backup/kubeconfig-backup-$(date +%Y%m%d).conf

# Backup cluster config
kubectl get all --all-namespaces -o yaml > backup/cluster-backup.yaml
```

### Restore

```bash
# Restore from backup
kubectl apply -f backup/cluster-backup.yaml
```
