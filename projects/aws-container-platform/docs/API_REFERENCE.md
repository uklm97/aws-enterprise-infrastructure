# 📚 API Reference

## EKS Cluster Manager

### Class: EKSClusterManager

```python
from python.eks_management import EKSClusterManager

manager = EKSClusterManager(region='us-east-1')
```

### Methods

#### create_cluster
```python
def create_cluster(self, cluster_name: str, cluster_config: Dict[str, Any]) -> Optional[str]:
    """
    Create EKS cluster with comprehensive configuration.
    
    Args:
        cluster_name: Name of the EKS cluster
        cluster_config: Cluster configuration dictionary
        
    Returns:
        Cluster ARN or None if failed
        
    Raises:
        ValueError: If configuration is invalid
    """
```

#### create_nodegroup
```python
def create_nodegroup(self, cluster_name: str, nodegroup_name: str, 
                     nodegroup_config: Dict[str, Any]) -> Optional[str]:
    """Create EKS node group."""
```

#### install_addon
```python
def install_addon(self, cluster_name: str, addon_name: str, 
                  addon_config: Dict[str, Any]) -> Optional[str]:
    """Install EKS addon."""
```

#### get_cluster_status
```python
def get_cluster_status(self, cluster_name: str) -> Dict[str, Any]:
    """Get cluster status and information."""
```

#### list_clusters
```python
def list_clusters(self) -> List[Dict[str, Any]]:
    """List all EKS clusters."""
```

## Kubernetes Manager

### Class: KubernetesManager

```python
from python.container_orchestration import KubernetesManager

k8s = KubernetesManager()
```

### Methods

#### create_namespace
```python
def create_namespace(self, namespace: str, 
                     labels: Dict[str, str] = None) -> bool:
    """Create Kubernetes namespace."""
```

#### deploy_application
```python
def deploy_application(self, namespace: str, 
                       deployment_config: Dict[str, Any]) -> bool:
    """Deploy application to Kubernetes."""
```

#### scale_deployment
```python
def scale_deployment(self, namespace: str, 
                     deployment_name: str, replicas: int) -> bool:
    """Scale deployment to specified replicas."""
```

#### get_pod_status
```python
def get_pod_status(self, namespace: str = None) -> List[Dict[str, Any]]:
    """Get pod status in namespace."""
```

## ECR Manager

### Class: ECRManager

```python
from python.container_registry import ECRManager

ecr = ECRManager(region='us-east-1')
```

### Methods

#### create_repository
```python
def create_repository(self, repository_name: str, 
                      repository_config: Dict[str, Any] = None) -> Optional[str]:
    """Create ECR repository."""
```

#### list_images
```python
def list_images(self, repository_name: str, 
                max_results: int = 100) -> List[Dict[str, Any]]:
    """List images in repository."""
```

#### start_image_scan
```python
def start_image_scan(self, repository_name: str, 
                     image_tag: str) -> bool:
    """Start image vulnerability scan."""
```

#### get_authorization_token
```python
def get_authorization_token(self) -> Dict[str, str]:
    """Get ECR authorization token for Docker login."""
```

## Prometheus Manager

### Class: PrometheusManager

```python
from python.monitoring import PrometheusManager

prometheus = PrometheusManager(region='us-east-1')
```

### Methods

#### install_prometheus_operator
```python
def install_prometheus_operator(self, cluster_name: str, 
                               namespace: str = 'monitoring') -> bool:
    """Install Prometheus Operator using Helm."""
```

#### create_service_monitor
```python
def create_service_monitor(self, service_monitor_config: Dict[str, Any]) -> bool:
    """Create ServiceMonitor for Prometheus."""
```

#### setup_node_exporter
```python
def setup_node_exporter(self, namespace: str = 'monitoring') -> bool:
    """Setup Node Exporter for node metrics."""
```

## Configuration Examples

### Cluster Config

```python
cluster_config = {
    'subnet_ids': ['subnet-12345', 'subnet-67890'],
    'kubernetes_version': '1.27',
    'endpoint_public_access': True,
    'endpoint_private_access': True,
    'enabled_log_types': ['api', 'audit', 'authenticator'],
    'tags': {'Environment': 'production'}
}
```

### Node Group Config

```python
nodegroup_config = {
    'subnet_ids': ['subnet-12345'],
    'instance_types': ['t3.medium'],
    'capacity_type': 'ON_DEMAND',
    'min_size': 1,
    'max_size': 10,
    'desired_size': 3,
    'tags': {'NodeGroup': 'primary'}
}
```

### Deployment Config

```python
deployment_config = {
    'name': 'my-app',
    'replicas': 3,
    'labels': {'app': 'my-app'},
    'containers': [{
        'name': 'my-app',
        'image': 'my-app:v1.0',
        'ports': [{'port': 8080}],
        'requests': {'cpu': '100m', 'memory': '128Mi'},
        'limits': {'cpu': '500m', 'memory': '512Mi'}
    }]
}
```

## Error Handling

All methods return appropriate values on failure:
- `None` for functions returning objects
- `False` for functions returning booleans
- `[]` for functions returning lists
- `{}` for functions returning dictionaries

Errors are logged using Python logging module.
