# 🏗️ Architecture Guide

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│          AWS Container & Kubernetes Platform            │
└─────────────────────────────────────────────────────────┘
                            │
            ┌───────────────┼───────────────┐
            │               │               │
        ┌───▼────┐    ┌────▼────┐    ┌──────▼──────┐
        │   EKS  │    │   ECR   │    │ Monitoring  │
        │Cluster │    │Registry │    │             │
        └────────┘    └─────────┘    └─────────────┘
            │               │              │
    ┌───────┴────────┬──────┴────┬────────┴─────┐
    │                │           │              │
┌───▼────┐    ┌─────▼─┐    ┌───▼────┐    ┌────▼────┐
│ Control│    │ Worker│    │Container│   │ Logging │
│ Plane  │    │ Nodes │    │ Registry│   │ Systems │
└────────┘    └───────┘    └────────┘    └─────────┘
```

## Component Overview

### EKS Cluster
- **Purpose**: Kubernetes cluster management
- **Components**: 
  - Control Plane (AWS managed)
  - Worker Nodes (On-Demand + Spot)
  - Add-ons (VPC-CNI, CoreDNS, kube-proxy)
- **Features**:
  - Multi-AZ deployment
  - Auto-scaling
  - Encryption at rest
  - Private endpoints

### ECR Registry
- **Purpose**: Container image management
- **Features**:
  - Image scanning
  - Lifecycle policies
  - Cross-region replication
  - Access control
- **Repositories**: app, api, frontend, worker

### Monitoring Stack
- **Prometheus**: Metrics collection
- **Grafana**: Visualization
- **Node Exporter**: Node metrics
- **Kube-state-metrics**: Kubernetes metrics

## Network Architecture

```
┌──────────────────────────────────┐
│          VPC (10.0.0.0/16)       │
│                                  │
│  ┌────────────────────────────┐  │
│  │  Public Subnets (3)        │  │
│  │  - NAT Gateway             │  │
│  │  - Load Balancer           │  │
│  └──────────────┬─────────────┘  │
│                 │                │
│  ┌──────────────▼─────────────┐  │
│  │  Private Subnets (3)       │  │
│  │  - EKS Cluster             │  │
│  │  - Worker Nodes            │  │
│  │  - RDS (optional)          │  │
│  └────────────────────────────┘  │
│                                  │
└──────────────────────────────────┘
```

## Security Architecture

```
┌──────────────────────────────────────┐
│      Security & Compliance           │
├──────────────────────────────────────┤
│ ✓ Encryption at Rest (KMS)           │
│ ✓ Encryption in Transit (TLS)        │
│ ✓ Network Policies                   │
│ ✓ RBAC Configuration                 │
│ ✓ Pod Security Policies              │
│ ✓ CloudWatch Logging                 │
│ ✓ CloudTrail Audit Logging           │
└──────────────────────────────────────┘
```

## Deployment Architecture

```
Terraform
    │
    ├─► VPC & Networking
    ├─► EKS Cluster
    ├─► Node Groups
    ├─► ECR Repositories
    ├─► KMS Keys
    ├─► CloudWatch
    └─► IAM Roles & Policies
         │
         └─► Helm Charts
              ├─► AWS Load Balancer Controller
              ├─► Cluster Autoscaler
              └─► Metrics Server
```

## Data Flow

```
Application Push
       │
       ▼
   Docker Build
       │
       ▼
   ECR Push
       │
       ▼
   EKS Deploy
       │
       ├─► Kubelet pulls image
       │
       ├─► Container starts
       │
       └─► Monitoring collects metrics
```

## Scaling Architecture

### Horizontal Pod Autoscaling (HPA)
- Monitors CPU/Memory usage
- Scales pods 1-10 replicas
- Minimum 2, Maximum 10

### Cluster Autoscaling
- Monitors node capacity
- Auto-scales node groups
- Minimum 1, Maximum 10 nodes
- Supports on-demand and spot instances

## Module Structure

```
python/
├── eks_management/
│   ├── cluster_manager.py    # Cluster operations
│   └── __init__.py
├── container_orchestration/
│   ├── kubernetes_manager.py  # K8s resources
│   └── __init__.py
├── container_registry/
│   ├── ecr_manager.py        # ECR operations
│   └── __init__.py
└── monitoring/
    ├── prometheus_manager.py  # Monitoring setup
    └── __init__.py
```

## State Management

```
Terraform State
    │
    ├─► Local (terraform.tfstate)
    └─► Remote (S3 backend - recommended)

Kubernetes State
    │
    └─► etcd (AWS managed)
```

## Disaster Recovery

```
Backup Strategy
├─► EKS Cluster: Native AWS snapshots
├─► ECR Images: Cross-region replication
├─► Data: Kubernetes persistent volumes
└─► Configuration: Git version control
```
