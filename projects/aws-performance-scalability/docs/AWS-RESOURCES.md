# What Gets Created on AWS

When you run `terraform apply`, this is what appears in your AWS account:

## 1. Network Load Balancer (NLB)
- **Purpose:** Receives traffic, splits between servers
- **Cost:** ~$20/month
- **In AWS Console:** Services → EC2 → Load Balancers
- **Name:** app-nlb
- **Your app URL:** app-nlb-123456.us-east-1.elb.amazonaws.com

## 2. Auto Scaling Group (ASG)
- **Purpose:** Manages servers, adds/removes based on demand
- **Cost:** Included with instances
- **In AWS Console:** Services → EC2 → Auto Scaling Groups
- **Name:** app-asg-[timestamp]
- **Does:** Keep 2-20 servers, monitor CPU, auto-add if CPU > 70%

## 3. EC2 Instances
- **Purpose:** Your actual servers
- **Cost:** ~$6/month per instance
- **In AWS Console:** Services → EC2 → Instances
- **Initial Count:** 5 running
- **What they run:** Apache web server + your app
- **Managed by:** Auto Scaling Group (don't manually edit)

## 4. Security Group
- **Purpose:** Firewall
- **Cost:** Free
- **In AWS Console:** Services → EC2 → Security Groups
- **Name:** app-sg
- **Allows:** Port 80 (HTTP), Port 443 (HTTPS)
- **Blocks:** Everything else

## 5. CloudWatch Alarms
- **Purpose:** Monitor and alert
- **Cost:** Minor charge
- **In AWS Console:** Services → CloudWatch → Alarms
- **Alarms:** High CPU, High Memory
- **Actions:** Trigger scaling, send emails

## 6. IAM Role
- **Purpose:** Permission for servers
- **Cost:** Free
- **Permissions:** Send metrics, read configs
- **Safety:** No dangerous permissions

## 7. CloudWatch Logs
- **Purpose:** Store logs from servers
- **Cost:** Minor charge
- **In AWS Console:** Services → CloudWatch → Logs
- **Contains:** Apache logs, app errors

## 8. VPC and Subnets
- **Purpose:** Network setup
- **Cost:** Free
- **Uses:** Default VPC

---

## How It All Connects

```
Internet
  ↓
Load Balancer (port 80, 443)
  ↓ (splits traffic)
  ├→ Server 1
  ├→ Server 2
  ├→ Server 3
  ├→ Server 4
  └→ Server 5
  ↓
Auto Scaling watches CPU
  → If CPU high: Add servers
  → If CPU low: Remove servers
  ↓
CloudWatch monitors
  → Sends alerts
  → Logs everything
```

---

## Cost Breakdown

```
5 servers (t3.medium):         $30/month
Load Balancer:                 $20/month
Data transfer:                 $10/month
Monitoring:                    $5/month
─────────────────────────────
Total:                         ~$65/month
```

---

## Useful Commands

### See your servers
```bash
aws ec2 describe-instances
```

### Check Auto Scaling Group
```bash
aws autoscaling describe-auto-scaling-groups \
  --auto-scaling-group-names app-asg
```

### View scaling history
```bash
aws autoscaling describe-scaling-activities \
  --auto-scaling-group-name app-asg
```

### View CPU metrics
```bash
aws cloudwatch get-metric-statistics \
  --namespace AWS/EC2 \
  --metric-name CPUUtilization \
  --dimensions Name=AutoScalingGroupName,Value=app-asg \
  --start-time 2024-01-15T00:00:00Z \
  --end-time 2024-01-16T00:00:00Z \
  --period 300 \
  --statistics Average
```

---

## What NOT to Do

❌ Don't manually start/stop instances
❌ Don't delete the load balancer
❌ Don't edit security groups manually
❌ Don't manually add instances

**Why?** Auto Scaling Group will fix it, things break, or costs go up.

---

## Delete Everything

```bash
cd terraform
terraform destroy
# Type: yes
```

Everything gone in 2 minutes. You stop being charged.

---

## Emergency Stop

Costs too high?

```bash
aws autoscaling update-auto-scaling-group \
  --auto-scaling-group-name app-asg \
  --max-size 2 \
  --desired-capacity 2
```

This stops scaling immediately.

Then delete:
```bash
terraform destroy
```
