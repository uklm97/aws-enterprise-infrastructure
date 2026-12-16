# Deployment Guide

## Prerequisites

- AWS CLI configured
- Python 3.8+
- Terraform (optional, for IaC)
- Appropriate AWS permissions

## Deployment Steps

### Step 1: Prepare Environment

```bash
# Clone repository
cd aws-multi-region-dr

# Install dependencies
pip install -r requirements.txt

# Configure AWS credentials
aws configure
```

### Step 2: Configure Regions

```python
from python.dr_manager.dr_orchestrator import DROrchestrator

# Configure your regions
dr = DROrchestrator(
    primary_region="us-east-1",
    secondary_region="us-west-2",
    rto_minutes=15,
    rpo_minutes=5
)
```

### Step 3: Setup Primary Region

1. Launch EC2 instances
2. Create RDS database
3. Configure S3 buckets
4. Setup load balancers

### Step 4: Setup Secondary Region

1. Create standby instances
2. Create RDS read replica
3. Enable S3 cross-region replication
4. Configure health checks

### Step 5: Configure Failover

```python
# Test failover configuration
health = dr.assess_dr_health()
print(health)
```

### Step 6: Verify Deployment

```bash
# Run tests
pytest -v

# Check coverage
pytest --cov=python --cov-report=term-missing
```

## Infrastructure as Code

### Using Terraform

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

### Terraform Modules

- dr_infrastructure - Main DR setup
- replication - Data replication
- monitoring - Monitoring setup
- failover - Failover configuration

## Validation

Verify deployment:
- [ ] DR Orchestrator connects to AWS
- [ ] Primary region healthy
- [ ] Secondary region ready
- [ ] Replication active
- [ ] Health checks passing
- [ ] Failover tested
- [ ] Recovery tested
- [ ] All tests passing

## Post-Deployment

1. Run comprehensive tests
2. Verify monitoring active
3. Test failover procedures
4. Document configuration
5. Train team members
6. Setup on-call rotation

## Rollback

If needed, rollback deployment:

```bash
# Terraform rollback
terraform destroy

# Manual cleanup
aws ec2 terminate-instances --region us-west-2 --instance-ids <ids>
aws rds delete-db-instance --region us-west-2 --db-instance-identifier <id>
```

## Monitoring Deployment

Monitor deployment:
1. CloudWatch metrics
2. Health check status
3. Replication lag
4. Error logs
5. Performance metrics

## Production Deployment

For production:
1. Use production accounts
2. Enable additional monitoring
3. Setup alerting
4. Configure backup accounts
5. Run extensive testing
6. Brief operations team
7. Schedule maintenance window
8. Execute deployment
9. Monitor closely post-deployment

