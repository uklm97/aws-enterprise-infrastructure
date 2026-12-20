# Getting Started Guide - AWS Performance & Scalability Framework

## What is This?

This framework automatically scales and monitors your AWS applications. It acts like an autopilot that:
- Scales servers up/down based on demand
- Monitors performance in real-time
- Tests system under load
- Provides optimization recommendations

## Prerequisites

### Install Required Software
1. **Python 3.8+** - https://www.python.org/downloads/
2. **Terraform** - https://www.terraform.io/downloads
3. **AWS CLI** - https://aws.amazon.com/cli/

### Setup AWS
```bash
# Install and configure AWS CLI
pip install awscli
aws configure
# Enter: Access Key ID, Secret Access Key, Region (us-east-1)
```

### Clone Repository
```bash
cd /path/to/projects
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-performance-scalability
```

## Quick Start

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure Settings
Edit `config/autoscaling_config.yaml`:
```yaml
capacity:
  min_size: 2
  max_size: 20
  desired_capacity: 5
```

Edit `config/load_testing_config.yaml`:
```yaml
general:
  endpoint: "http://your-app-url.com"
```

### Step 3: Deploy with Terraform
```bash
cd terraform
terraform init
terraform plan
terraform apply
# Type: yes
```

**What Gets Created:**
- Network Load Balancer
- Auto Scaling Group (5 instances)
- CloudWatch Alarms
- Scaling Policies

## Architecture

```
Users/API Requests
        ↓
  Network Load Balancer
        ↓
    EC2 Instances (Auto Scaling)
        ↓
   CloudWatch Monitoring
```

## Testing Your Deployment

### Get Application URL
```bash
cd terraform
terraform output access_url
```

### Run Load Test
```bash
python scripts/load_test_runner.py
```

### View Results
```
Total Requests: 100
Success Rate: 98.00%
Avg Response Time: 0.039s
P95 Response Time: 0.065s
```

## How Auto-Scaling Works

```
CPU Usage Monitored Every 5 Minutes
        ↓
IF CPU > 70%  →  Add servers
IF CPU < 20%  →  Remove servers
        ↓
Load Balancer automatically routes to new servers
```

## Monitoring

View metrics in AWS Console:
1. Go to CloudWatch
2. Click Dashboards
3. Watch CPU, Memory, Response Time, Success Rate

## Scaling Events

```bash
# View current ASG
aws autoscaling describe-auto-scaling-groups \
  --auto-scaling-group-names app-asg

# View scaling history
aws autoscaling describe-scaling-activities \
  --auto-scaling-group-name app-asg --max-records 10
```

## Configuration Files

### autoscaling_config.yaml
- min_size: Minimum servers (keep ≥ 2)
- max_size: Maximum servers (cost control)
- CPU threshold: 80% triggers alarm

### load_testing_config.yaml
- endpoint: URL to test
- num_requests: Total test requests
- num_threads: Concurrent requests

## Troubleshooting

### Servers rapidly scale up/down
```yaml
# Increase cooldown in config/autoscaling_config.yaml
scale_out_cooldown: 600   # Wait 10 min before scaling up
scale_in_cooldown: 1200   # Wait 20 min before scaling down
```

### High error rate in load test
```bash
# Check if app is running
curl http://your-load-balancer-dns/health

# Check target health
aws elbv2 describe-target-health --target-group-arn <arn>
```

## Cost Estimate (USD/month)
- 5 t3.medium instances: ~$30
- Network Load Balancer: ~$20
- Monitoring & data: ~$10
- **Total: ~$60/month**

## Optimization Tips
1. Lower max_size to prevent runaway costs
2. Use smaller instances (t3.small)
3. Enable scheduled scaling for off-hours
4. Monitor CloudWatch metrics regularly

## Common Commands
```bash
# Manual scaling
aws autoscaling set-desired-capacity \
  --auto-scaling-group-name app-asg --desired-capacity 10

# View metrics
aws cloudwatch get-metric-statistics \
  --namespace AWS/EC2 --metric-name CPUUtilization \
  --dimensions Name=AutoScalingGroupName,Value=app-asg \
  --start-time 2024-01-15T00:00:00Z \
  --end-time 2024-01-15T23:59:59Z --period 300 --statistics Average
```

## Next Steps
1. Deploy infrastructure
2. Run load tests
3. Monitor CloudWatch dashboard
4. Set up alerts
5. Document configurations
6. Set up CI/CD integration

## Resources
- [AWS Auto Scaling](https://docs.aws.amazon.com/autoscaling/)
- [CloudWatch Docs](https://docs.aws.amazon.com/cloudwatch/)
- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/)

**Always test in non-production first!**
