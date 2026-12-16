# ⚙️ Configuration Guide

## Terraform Variables

### Basic Configuration

```hcl
aws_region     = "us-east-1"
project_name   = "aws-container-platform"
environment    = "production"
cluster_name   = "prod-eks-cluster"
```

### VPC Configuration

```hcl
vpc_cidr             = "10.0.0.0/16"
availability_zones   = ["us-east-1a", "us-east-1b", "us-east-1c"]
private_subnet_cidrs = ["10.0.1.0/24", "10.0.2.0/24", "10.0.3.0/24"]
public_subnet_cidrs  = ["10.0.101.0/24", "10.0.102.0/24", "10.0.103.0/24"]
single_nat_gateway   = false  # Set to true for cost savings
```

### EKS Configuration

```hcl
kubernetes_version            = "1.27"
cluster_endpoint_public_access  = true
cluster_endpoint_private_access = true
```

### Node Group Configuration

```hcl
node_instance_types = ["t3.medium"]
node_capacity_type  = "ON_DEMAND"
node_min_size       = 1
node_max_size       = 10
node_desired_size   = 3
node_disk_size      = 50
node_disk_type      = "gp3"
```

### Spot Instances Configuration

```hcl
spot_instance_types = ["t3.medium", "t3.large", "t3.xlarge"]
spot_min_size       = 0
spot_max_size       = 5
spot_desired_size   = 0
```

### ECR Configuration

```hcl
ecr_repositories = [
  "app",
  "api", 
  "frontend",
  "worker"
]
```

### Monitoring Configuration

```hcl
install_aws_load_balancer_controller = true
aws_load_balancer_controller_version = "1.6.2"

install_cluster_autoscaler    = true
cluster_autoscaler_version    = "9.29.0"

install_metrics_server        = true
metrics_server_version        = "3.10.0"

log_retention_days            = 30
create_alarms                 = true
```

## Python Configuration

### EKS Manager Configuration

```python
from python.eks_management import EKSClusterManager

# Initialize with custom region
manager = EKSClusterManager(region='us-west-2')

# Cluster configuration
cluster_config = {
    'subnet_ids': ['subnet-12345', 'subnet-67890'],
    'kubernetes_version': '1.27',
    'endpoint_public_access': True,
    'endpoint_private_access': True,
    'enabled_log_types': [
        'api',
        'audit',
        'authenticator',
        'controllerManager',
        'scheduler'
    ],
    'encryption_config': [{
        'resources': ['secrets'],
        'provider': {
            'keyArn': 'arn:aws:kms:us-east-1:ACCOUNT:key/12345'
        }
    }],
    'tags': {
        'Environment': 'production',
        'Project': 'my-project'
    }
}

# Create cluster
cluster_arn = manager.create_cluster('my-cluster', cluster_config)
```

### Kubernetes Configuration

```python
from python.container_orchestration import KubernetesManager

# Initialize
k8s = KubernetesManager(kubeconfig_path='~/.kube/config')

# Deployment configuration
deployment_config = {
    'name': 'my-app',
    'replicas': 3,
    'labels': {
        'app': 'my-app',
        'version': 'v1.0.0'
    },
    'containers': [{
        'name': 'my-app',
        'image': 'my-registry/my-app:v1.0.0',
        'ports': [{'port': 8080, 'name': 'http'}],
        'env': [
            {'name': 'ENV', 'value': 'production'},
            {'name': 'LOG_LEVEL', 'value': 'info'}
        ],
        'requests': {'cpu': '100m', 'memory': '128Mi'},
        'limits': {'cpu': '500m', 'memory': '512Mi'},
        'liveness_probe': {
            'httpGet': {'path': '/health', 'port': 8080},
            'initialDelaySeconds': 30,
            'periodSeconds': 10
        },
        'readiness_probe': {
            'httpGet': {'path': '/ready', 'port': 8080},
            'initialDelaySeconds': 10,
            'periodSeconds': 5
        }
    }],
    'service': {
        'name': 'my-app-service',
        'selector': {'app': 'my-app'},
        'type': 'LoadBalancer',
        'ports': [
            {'port': 80, 'target_port': 8080, 'protocol': 'TCP'}
        ]
    }
}

# Deploy
k8s.deploy_application('production', deployment_config)
```

### ECR Configuration

```python
from python.container_registry import ECRManager

ecr = ECRManager(region='us-east-1')

# Repository configuration
repo_config = {
    'image_tag_mutability': 'MUTABLE',
    'scan_on_push': True,
    'lifecycle_policy': {
        'rules': [{
            'rulePriority': 1,
            'description': 'Keep last 10 production images',
            'selection': {
                'tagStatus': 'tagged',
                'tagPrefixList': ['prod', 'production'],
                'countType': 'imageCountMoreThan',
                'countNumber': 10
            },
            'action': {'type': 'expire'}
        }]
    }
}

# Create repository
repo_uri = ecr.create_repository('my-app', repo_config)
```

## Environment Variables

```bash
# AWS Configuration
export AWS_REGION=us-east-1
export AWS_PROFILE=default
export AWS_ACCOUNT_ID=123456789012

# Kubernetes
export KUBECONFIG=~/.kube/config
export KUBECTL_CONTEXT=my-cluster

# Application
export APP_ENV=production
export LOG_LEVEL=info
export DEBUG=false
```

## Configuration Files

### ~/.kube/config

```yaml
apiVersion: v1
clusters:
- cluster:
    certificate-authority-data: LS0tLS1CRUdJTi...
    server: https://eks-cluster.eks.us-east-1.amazonaws.com
  name: my-cluster
contexts:
- context:
    cluster: my-cluster
    user: aws-user
  name: my-cluster
current-context: my-cluster
kind: Config
preferences: {}
users:
- name: aws-user
  user:
    exec:
      apiVersion: client.authentication.k8s.io/v1beta1
      command: aws
      args:
      - eks
      - get-token
      - --cluster-name
      - my-cluster
```

## Configuration Best Practices

1. **Use terraform.tfvars** - Keep configuration separate from code
2. **Environment Separation** - Different configs for dev/staging/prod
3. **Sensitive Data** - Use AWS Secrets Manager or HashiCorp Vault
4. **Version Control** - Commit configuration to Git (except secrets)
5. **Documentation** - Document all custom configurations
6. **Testing** - Test configuration changes before production
