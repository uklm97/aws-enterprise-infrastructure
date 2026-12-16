# 💰 Cost Summary & Optimization Guide

## Cost Breakdown

### EKS Cluster Costs

#### Control Plane
- **Cost**: $0.10 per hour ($73/month)
- **Fixed**: Regardless of cluster size
- **Included**: API server, scheduler, controller manager

#### Worker Nodes (On-Demand)
Example with 3 x t3.medium nodes:
- **Instance Type**: t3.medium (2 vCPU, 4 GB RAM)
- **Cost per Instance**: $0.0416/hour
- **Total Monthly**: ~$90 per instance × 3 = $270/month

#### Data Transfer
- **In/Out within region**: Free
- **Inter-region**: $0.02/GB
- **Internet egress**: $0.09/GB (first 1 GB free)

### ECR Costs

- **Storage**: $0.10/GB/month
- **Data transfer**: $0.09/GB (egress)
- **Image scan**: $0.05 per image scan

### Networking

- **NAT Gateway**: $0.045/hour (~$32/month)
- **Elastic Load Balancer**: $0.025/hour (~$18/month)
- **VPC Flow Logs**: $0.50 per million records

### Storage

- **EBS Volume (gp3)**: $0.08/GB/month
- **Example 50GB**: ~$4/month per node

## Monthly Cost Estimates

### Small Cluster (Dev/Test)
- EKS Control Plane: $73
- Nodes (1x t3.micro): $10
- Networking: $50
- **Total**: ~$133/month

### Medium Cluster (Staging)
- EKS Control Plane: $73
- Nodes (3x t3.small): $90
- Networking: $60
- Storage: $12
- **Total**: ~$235/month

### Large Cluster (Production)
- EKS Control Plane: $73
- Nodes (5x t3.medium): $200
- Networking: $100
- Storage: $40
- **Total**: ~$413/month

## Cost Optimization Strategies

### 1. Use Spot Instances

```hcl
# Replace on-demand with spot instances
spot_desired_size = 2  # 2 spot instances
spot_max_size     = 5

# Cost savings: 70-90%
# Example: t3.medium spot = $0.012/hour (~$8.64/month)
```

**Savings**: ~$180/month for 2 nodes

### 2. Right-Size Instances

```hcl
# Instead of t3.medium (2 vCPU, 4GB)
# Use t3.small (2 vCPU, 2GB) for less resource-intensive apps

node_instance_types = ["t3.small"]  # Saves $45/month per node
```

**Savings**: ~$45/month per node

### 3. Single NAT Gateway

```hcl
# For non-production environments
single_nat_gateway = true  # Saves $32/month
```

**Savings**: ~$32/month

### 4. Implement HPA

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: app-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: my-app
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
```

### 5. Use Reserved Instances

For long-term commitments:
- **1-year**: 31% discount
- **3-year**: 60% discount

Example: t3.medium on-demand = $30/month
- **Reserved 1-year**: $20.70/month (saves $9.30/month)
- **Reserved 3-year**: $12/month (saves $18/month)

### 6. Image Lifecycle Policies

```python
lifecycle_policy = {
    'rules': [
        {
            'rulePriority': 1,
            'description': 'Delete untagged images after 7 days',
            'selection': {
                'tagStatus': 'untagged',
                'countType': 'sinceImagePushed',
                'countUnit': 'days',
                'countNumber': 7
            },
            'action': {'type': 'expire'}
        }
    ]
}
```

**Savings**: Reduces storage costs by removing old images

### 7. VPC Flow Logs Optimization

```bash
# Only log rejected traffic instead of all traffic
aws ec2 create-flow-logs \
  --resource-type NetworkInterface \
  --traffic-type REJECT \
  --log-group-name /aws/vpc/flow-logs
```

**Savings**: ~$0.25-0.50/month

## Cost Monitoring

### CloudWatch Metrics

```bash
# Track EKS cluster costs
aws ce get-cost-and-usage \
  --time-period Start=2023-01-01,End=2023-01-31 \
  --granularity MONTHLY \
  --metrics "UnblendedCost"
```

### AWS Cost Explorer

1. Go to AWS Cost Explorer console
2. Filter by Service = EKS
3. View costs by resource

### Set Billing Alarms

```bash
aws cloudwatch put-metric-alarm \
  --alarm-name eks-monthly-cost \
  --alarm-actions arn:aws:sns:us-east-1:ACCOUNT:alerts \
  --metric-name EstimatedCharges \
  --statistic Maximum \
  --period 86400 \
  --threshold 500 \
  --comparison-operator GreaterThanThreshold
```

## Example: Optimized Configuration

```hcl
# Production cluster with cost optimization
aws_region           = "us-east-1"
cluster_name         = "prod-cluster"
kubernetes_version   = "1.27"

# Network optimization
single_nat_gateway   = false
vpc_cidr             = "10.0.0.0/16"

# Node optimization
node_instance_types  = ["t3.small"]  # Right-sized
node_desired_size    = 2
node_max_size        = 5

# Spot instances for additional capacity
spot_instance_types  = ["t3.small", "t3.medium"]
spot_desired_size    = 3
spot_max_size        = 10

# Logging optimization
log_retention_days   = 14  # Shorter retention
```

**Monthly Savings**: ~$200+ compared to baseline

## Additional Cost Considerations

- **Data egress**: Monitor cross-region communication
- **Route53 DNS**: $0.50 per hosted zone/month
- **ACM Certificates**: Free for AWS resources
- **CloudTrail**: $2.00 per 100,000 events
- **Secrets Manager**: $0.40 per secret/month
