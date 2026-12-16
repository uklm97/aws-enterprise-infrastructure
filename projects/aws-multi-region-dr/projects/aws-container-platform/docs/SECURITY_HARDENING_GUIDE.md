# 🔒 Security Hardening Guide

## Overview

This guide provides security best practices and hardening recommendations for the AWS Container & Kubernetes Platform.

## Infrastructure Security

### VPC Configuration

```bash
# Enable VPC Flow Logs
aws ec2 create-flow-logs \
  --resource-type VPC \
  --resource-ids vpc-12345 \
  --traffic-type ALL \
  --log-destination-type cloud-watch-logs \
  --log-group-name /aws/vpc/flow-logs
```

### Network Policies

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: deny-all-ingress
spec:
  podSelector: {}
  policyTypes:
  - Ingress
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-app-traffic
spec:
  podSelector:
    matchLabels:
      app: my-app
  policyTypes:
  - Ingress
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          name: production
    ports:
    - protocol: TCP
      port: 8080
```

## EKS Security

### Enable Encryption

```hcl
# In terraform/main.tf
cluster_encryption_config = {
  provider_key_arn = aws_kms_key.eks.arn
  resources        = ["secrets"]
}
```

### RBAC Configuration

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: app-reader
rules:
- apiGroups: [""]
  resources: ["pods", "pods/logs"]
  verbs: ["get", "watch", "list"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: app-reader-binding
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: Role
  name: app-reader
subjects:
- kind: ServiceAccount
  name: app-sa
  namespace: production
```

### Pod Security Policies

```yaml
apiVersion: policy/v1beta1
kind: PodSecurityPolicy
metadata:
  name: restricted
spec:
  privileged: false
  allowPrivilegeEscalation: false
  requiredDropCapabilities:
  - ALL
  volumes:
  - configMap
  - emptyDir
  - projected
  - secret
  - downwardAPI
  - persistentVolumeClaim
  hostNetwork: false
  hostIPC: false
  hostPID: false
  runAsUser:
    rule: MustRunAsNonRoot
  seLinux:
    rule: MustRunAs
    seLinuxOptions:
      level: "s0:c123,c456"
  fsGroup:
    rule: MustRunAs
  readOnlyRootFilesystem: false
```

## Container Security

### Image Scanning

```python
from python.container_registry import ECRManager

ecr = ECRManager()

# Start image scan
ecr.start_image_scan('my-repo', 'v1.0.0')

# Get scan findings
findings = ecr.get_image_scan_findings('my-repo', 'sha256:abc123')
```

### Image Signing & Verification

```bash
# Generate signing key
gpg --generate-key

# Sign image
cosign sign --key cosign.key \
  account-id.dkr.ecr.us-east-1.amazonaws.com/my-app:v1.0

# Verify signature
cosign verify --key cosign.pub \
  account-id.dkr.ecr.us-east-1.amazonaws.com/my-app:v1.0
```

## Access Control

### IAM Policy Template

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "eks:DescribeCluster",
        "eks:ListClusters"
      ],
      "Resource": "*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "ecr:GetDownloadUrlForLayer",
        "ecr:BatchGetImage",
        "ecr:PutImage",
        "ecr:InitiateLayerUpload",
        "ecr:UploadLayerPart",
        "ecr:CompleteLayerUpload"
      ],
      "Resource": "arn:aws:ecr:us-east-1:ACCOUNT:repository/my-repo"
    }
  ]
}
```

## Monitoring & Logging

### Enable CloudTrail

```bash
aws cloudtrail create-trail \
  --name eks-audit-trail \
  --s3-bucket-name eks-audit-logs

aws cloudtrail start-logging \
  --trail-name eks-audit-trail
```

### Configure CloudWatch Alarms

```bash
aws cloudwatch put-metric-alarm \
  --alarm-name eks-failed-logins \
  --alarm-actions arn:aws:sns:us-east-1:ACCOUNT:alerts \
  --metric-name UnauthorizedAPICallsCount \
  --statistic Sum \
  --period 300 \
  --threshold 1
```

## Compliance

### CIS Kubernetes Benchmarks

Key controls:
- Restrict API access
- Use RBAC authorization
- Enable audit logging
- Use network policies
- Implement pod security policies
- Use secrets for sensitive data
- Enable encryption at rest

### PCI DSS Compliance

Required for payment processing:
- Encrypt data in transit (TLS 1.2+)
- Encrypt data at rest
- Implement access controls
- Maintain audit logs
- Regular security assessments
- Incident response procedures

## Secrets Management

### Using AWS Secrets Manager

```python
import boto3

secrets = boto3.client('secretsmanager')

# Store secret
response = secrets.create_secret(
    Name='db-password',
    SecretString='password123'
)

# Retrieve secret
secret = secrets.get_secret_value(
    SecretId='db-password'
)
```

### Using Kubernetes Secrets

```bash
# Create secret from files
kubectl create secret generic db-credentials \
  --from-literal=username=admin \
  --from-literal=password=secret123

# Reference in pod
env:
- name: DB_USERNAME
  valueFrom:
    secretKeyRef:
      name: db-credentials
      key: username
```

## Security Checklist

- [ ] Enable encryption at rest (KMS)
- [ ] Enable encryption in transit (TLS)
- [ ] Configure RBAC
- [ ] Enable audit logging
- [ ] Implement network policies
- [ ] Set up pod security policies
- [ ] Enable container image scanning
- [ ] Implement pod security standards
- [ ] Configure CloudTrail
- [ ] Set up CloudWatch monitoring
- [ ] Enable CloudWatch alarms
- [ ] Implement secrets management
- [ ] Regular security assessments
- [ ] Patch management strategy
- [ ] Incident response procedures
