# 🔧 Troubleshooting Guide

## Common Issues

### Cluster Connection Issues

**Problem**: Cannot connect to EKS cluster

```bash
# Error: Unable to connect to the server: x509: certificate signed by unknown authority
```

**Solution**:

```bash
# Update kubeconfig
aws eks update-kubeconfig --region us-east-1 --name my-cluster

# Verify connection
kubectl cluster-info
kubectl auth can-i create pods
```

### Node Group Issues

**Problem**: Nodes not joining cluster

```bash
# Check node status
aws ec2 describe-instances \
  --filters "Name=tag:aws:eks:cluster-name,Values=my-cluster"

# Check autoscaling group
aws autoscaling describe-auto-scaling-groups
```

**Solution**:

```bash
# Check node user data logs
aws ssm start-session --target i-1234567890abcdef0
# Then: tail -f /var/log/cloud-init-output.log

# Check security groups
aws ec2 describe-security-groups
```

### Pod Deployment Issues

**Problem**: Pods stuck in pending state

```bash
# Check pod events
kubectl describe pod <pod-name>

# Check resource quotas
kubectl describe resourcequota

# Check node capacity
kubectl top nodes
```

**Solution**:

```bash
# Scale node group
aws eks update-nodegroup-config \
  --cluster-name my-cluster \
  --nodegroup-name primary \
  --scaling-config minSize=1,maxSize=20,desiredSize=5

# Check resource requests
kubectl get pods -o yaml | grep -A 5 resources:
```

### Image Pull Errors

**Problem**: ImagePullBackOff errors

```bash
# Check pod logs
kubectl logs <pod-name>

# Check image exists in ECR
aws ecr describe-images --repository-name my-app
```

**Solution**:

```bash
# Push image to ECR
aws ecr get-login-password | docker login --username AWS --password-stdin account.dkr.ecr.us-east-1.amazonaws.com
docker push account.dkr.ecr.us-east-1.amazonaws.com/my-app:v1.0

# Update deployment with correct image
kubectl set image deployment/my-app my-app=account.dkr.ecr.us-east-1.amazonaws.com/my-app:v1.0
```

### Storage Issues

**Problem**: PersistentVolumeClaim stuck in pending

```bash
# Check PVC status
kubectl get pvc
kubectl describe pvc my-pvc

# Check storage class
kubectl get storageclass
```

**Solution**:

```bash
# Create storage class
kubectl apply -f - <<EOF
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: ebs-sc
provisioner: ebs.csi.aws.com
parameters:
  type: gp3
  iops: "3000"
  throughput: "125"
EOF
```

### Monitoring Issues

**Problem**: Prometheus not scraping metrics

```bash
# Check ServiceMonitor
kubectl get servicemonitor -n monitoring

# Check Prometheus targets
kubectl logs -n monitoring prometheus-operator-prometheus-0
```

**Solution**:

```bash
# Verify ServiceMonitor configuration
kubectl get servicemonitor -n monitoring -o yaml

# Check Prometheus targets UI
kubectl port-forward -n monitoring svc/prometheus-operated 9090:9090
# Visit http://localhost:9090/targets
```

## Debug Commands

### Cluster Debug

```bash
# Check cluster status
aws eks describe-cluster --name my-cluster

# View cluster events
kubectl get events --all-namespaces

# Check API server logs
kubectl logs -n kube-system -l component=kube-apiserver

# Check scheduler logs
kubectl logs -n kube-system -l component=kube-scheduler
```

### Node Debug

```bash
# SSH to node
aws ssm start-session --target i-1234567890abcdef0

# Check Docker
docker ps
docker logs <container-id>

# Check kubelet
journalctl -u kubelet -n 50

# Check node resources
top
df -h
```

### Pod Debug

```bash
# Interactive shell
kubectl exec -it <pod-name> -- /bin/bash

# Check pod definition
kubectl get pod <pod-name> -o yaml

# Stream logs
kubectl logs <pod-name> -f

# Previous pod logs (crashed)
kubectl logs <pod-name> --previous
```

## Performance Issues

### Cluster Slow

```bash
# Check node CPU/memory
kubectl top nodes

# Check pod CPU/memory
kubectl top pods --all-namespaces

# Check API server latency
kubectl logs -n kube-system -l component=kube-apiserver | grep latency
```

### Application Slow

```bash
# Check deployment replicas
kubectl get deployment
kubectl describe deployment my-app

# Check HPA status
kubectl get hpa
kubectl describe hpa my-app-hpa

# Scale up if needed
kubectl scale deployment my-app --replicas=5
```

## Logging & Diagnostics

### Enable Debug Logging

```python
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
```

### CloudWatch Logs

```bash
# View EKS cluster logs
aws logs tail /aws/eks/my-cluster/cluster --follow

# View API server logs
aws logs tail /aws/eks/my-cluster/cluster --follow --filter-pattern "api-server"
```

### Kubernetes Audit Logs

```bash
# Enable audit logging
aws eks update-cluster-config \
  --name my-cluster \
  --logging '{"clusterLogging":[{"types":["audit"],"enabled":true}]}'

# View audit logs
aws logs tail /aws/eks/my-cluster/cluster --follow --filter-pattern "audit"
```

## Recovery Procedures

### Cluster Recovery

```bash
# Create disaster recovery snapshot
aws ec2 create-image --instance-id i-1234567890abcdef0

# Restore from snapshot
aws ec2 describe-snapshots
```

### Application Recovery

```bash
# Restart deployment
kubectl rollout restart deployment/my-app

# Rollback to previous version
kubectl rollout undo deployment/my-app

# Manual pod restart
kubectl delete pod <pod-name> -n <namespace>
```

## Support Resources

- AWS EKS Documentation: https://docs.aws.amazon.com/eks/
- Kubernetes Documentation: https://kubernetes.io/docs/
- AWS Support: https://console.aws.amazon.com/support/
