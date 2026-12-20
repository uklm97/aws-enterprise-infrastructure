# Architecture Overview

## System Components

### 1. Network Load Balancer (NLB)
Distributes traffic across EC2 instances with ultra-high performance and low latency.

### 2. Auto Scaling Group
Manages EC2 instances - automatically adds/removes based on demand.

### 3. CloudWatch Monitoring
Tracks metrics: CPU, Network, Request Count, Response Time.

### 4. Scaling Policies
Maintains target CPU at 70% - automatically scales up/down.

## Component Flow

```
Users
  ↓
Internet Gateway
  ↓
Network Load Balancer
  ├─ Distributes traffic
  ├─ Health checking
  └─ Connection termination
  ↓
EC2 Instances (Auto Scaling)
  ├─ Instance 1
  ├─ Instance 2
  └─ Instance N
  ↓
CloudWatch Monitoring
  ├─ Metrics collection
  ├─ Alarm evaluation
  └─ Notifications
  ↓
Auto Scaling Decisions
  ├─ Add instances if CPU > 70%
  └─ Remove instances if CPU < 50%
```

## Per-Instance Architecture

```
EC2 Instance (t3.medium)
├─ Apache Web Server (Port 80)
├─ Application Code
├─ CloudWatch Agent
│  ├─ System metrics
│  └─ Custom metrics
└─ Security
   ├─ Security Group
   ├─ IAM Role
   └─ Encryption
```

## Monitoring Setup

```
Instances
  ↓
CloudWatch Agent
  ├─ CPU Utilization
  ├─ Memory Usage
  ├─ Network Traffic
  └─ Disk I/O
  ↓
CloudWatch Logs
  ├─ Application logs
  └─ Error logs
  ↓
CloudWatch Alarms
  ├─ High CPU (>80%)
  ├─ Low CPU (<20%)
  ├─ High Memory (>85%)
  └─ Error rate threshold
  ↓
Notifications
  ├─ SNS Topics
  ├─ Email alerts
  └─ Lambda functions
```

## Scaling Trigger Workflow

```
Every 5 Minutes:
  ↓
CloudWatch collects metrics
  ↓
Check average CPU across all instances
  ↓
Compare to target (70%)
  ↓
If CPU > 70%:
  ├─ Check cooldown period
  ├─ Add 1 instance
  ├─ Wait 5 minutes (cooldown)
  └─ Repeat check
  ↓
If CPU < 50%:
  ├─ Check cooldown period
  ├─ Remove 1 instance
  ├─ Wait 10 minutes (cooldown)
  └─ Repeat check
  ↓
Update desired capacity
  ↓
Launch/terminate instances
  ↓
Update load balancer targets
  ↓
Log activity to CloudWatch
```

## Real-World Example: Traffic Spike

```
Timeline of Events:

00:00 - Normal operation
  └─ 100 req/sec, CPU: 45%, 5 instances

00:05 - Traffic increases
  └─ 500 req/sec, CPU: 65%, 5 instances

00:10 - Heavy spike
  └─ 2000 req/sec, CPU: 85% ⚠️ ALERT!
  └─ Scaling policy triggered

00:15 - Scaling begins
  └─ Launch 2 new instances
  └─ Update load balancer
  └─ CPU target: 70%

00:20 - New instances ready
  └─ 2000 req/sec, CPU: 65%, 7 instances ✓
  └─ Traffic distributed
  └─ Performance good

02:00 - Traffic normalizes
  └─ 100 req/sec, CPU: 30%, 7 instances
  └─ Excess capacity detected

02:12 - After cooldown
  └─ CPU still low: 25%
  └─ Scale down: Remove 2 instances
  └─ 100 req/sec, CPU: 50%, 5 instances ✓

Result: Automatic cost optimization
```

## Security Layers

```
1. Perimeter Security
   └─ Security Group
      └─ Whitelist allowed ports (80, 443)
      └─ Deny all inbound by default

2. Network Layer
   └─ Network ACLs
   └─ VPC configuration
   └─ Subnet isolation

3. Instance Layer
   └─ IAM Roles and Policies
   └─ Encryption at rest
   └─ Encryption in transit

4. Application Layer
   └─ Application-level authentication
   └─ Authorization checks
   └─ Audit logging
```

## Failover & Resilience

```
Scenario: Instance Failure

Normal State:
  └─ 5 instances: Instance 1, 2, 3, 4, 5

Instance 2 Fails:
  ├─ CloudWatch health check fails
  ├─ Auto Scaling detects unhealthy instance
  ├─ Removes Instance 2 from load balancer
  ├─ Terminates Instance 2
  └─ Launches Instance 2b

Result:
  └─ 5 instances: Instance 1, 2b, 3, 4, 5
  └─ Zero downtime for users
  └─ Automatic recovery
  └─ No manual intervention
```

## Deployment Steps

```
1. Code Ready
   └─ GitHub repository cloned
   └─ Configuration files prepared

2. Terraform Plan
   └─ Review all resources to be created
   └─ Check costs and regions

3. Infrastructure Deployment
   └─ Create VPC resources
   └─ Launch EC2 instances
   └─ Configure load balancer
   └─ Setup scaling policies
   └─ Create CloudWatch alarms

4. Verification
   └─ Test load balancer DNS
   └─ Verify scaling policies working
   └─ Check CloudWatch metrics
   └─ Confirm alarms functional

5. Optimization
   └─ Adjust scaling thresholds
   └─ Tune instance types
   └─ Optimize configuration
   └─ Monitor performance
```

## Performance Optimization

```
Application Level:
├─ Code optimization
├─ Database tuning
├─ Caching strategies
└─ API compression

Infrastructure Level:
├─ Instance type selection
├─ Network optimization
├─ Load balancer tuning
└─ Storage optimization

Scaling Level:
├─ Policy tuning
├─ Cooldown adjustment
├─ Target selection
└─ Capacity planning
```

## Monitoring Points

```
Per-Instance:
├─ CPU Utilization
├─ Memory Usage
├─ Network I/O
├─ Disk I/O
└─ Application Logs

Load Balancer:
├─ Request count
├─ Target health
├─ Connection count
├─ Active connections
└─ Client TLS negotiation

Application:
├─ Response time
├─ Error rate
├─ Throughput
├─ Request latency
└─ Custom metrics
```

## Cost Model

```
Fixed Costs:
├─ Network Load Balancer: ~$20/month
├─ Data transfer: ~$10/month
└─ CloudWatch monitoring: ~$5/month

Variable Costs (per instance):
├─ t3.medium: ~$6/month
├─ 5 instances: ~$30/month
└─ Auto-scaling up to 20: ~$120/month max

Typical Monthly Cost:
└─ 5 instances: ~$60/month
└─ 20 instances: ~$180/month

Optimization:
└─ Scheduled scaling: Reduce off-hours costs
└─ Smaller instances: Use t3.small instead
└─ Reserved instances: Save 30-40%
```

---

See [GETTING_STARTED.md](GETTING_STARTED.md) for deployment details.
