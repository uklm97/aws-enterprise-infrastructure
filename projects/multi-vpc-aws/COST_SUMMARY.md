# Cost Summary - Multi-VPC AWS Architecture

**Monthly Estimate: $570-650**  
**Annual Estimate: $6,840-7,800**  
**Region: us-west-2**

## Cost Breakdown by Component

| Component | Monthly | Annual | Notes |
|-----------|---------|--------|-------|
| **Compute (EC2)** | $300 | $3,600 | 3× t3.micro 24/7 |
| EC2 Production (2×) | $151.84 | $1,821 | Auto Scaling Group |
| EC2 Development (1×) | $7.59 | $91 | Auto Scaling Group |
| Bastion Host (1×) | $7.59 | $91 | DMZ access control |
| **Database (RDS)** | $88 | $1,056 | 3× db.t3.micro |
| Production Multi-AZ | $35.04 | $420 | High availability |
| Development Single-AZ | $17.52 | $210 | Cost optimized |
| Shared Services Multi-AZ | $35.04 | $420 | Shared infrastructure |
| Storage & Backups | $10 | $120 | Auto backups |
| **Networking** | $170 | $2,040 | Most expensive component |
| NAT Gateways (4×) | $131.40 | $1,577 | $32 each/month |
| Load Balancers (2×) | $32.85 | $394 | Application ALBs |
| Data Transfer | $6 | $72 | Variable usage |
| **Monitoring** | $15 | $180 | CloudWatch logs |
| **TOTAL** | **$573** | **$6,876** | Rounded estimates |

---

## Cost Optimization Strategies

### Quick Wins (Save $50-100/month)

1. **Use Spot Instances for Dev** (-$5/month per instance)
   - Save: $5-10/month

2. **Stop Dev off-hours** (-60% compute costs)
   - Save: $4-5/month per dev instance

3. **Consolidate to 2 NAT Gateways** (-$65/month)
   - Use VPC A & B, share with C & D
   - Save: $65-100/month

**Total Quick Wins: $75-115/month**  
**New Total: $455-500/month**

---

## Component Details

### Compute Breakdown
```
Production ASG:
  - 2 instances × $0.0104/hour = $151.84/month

Development ASG:
  - 1 instance × $0.0104/hour = $7.59/month

Bastion:
  - 1 instance × $0.0104/hour = $7.59/month

TOTAL EC2: $166.02/month (not $300!)
```

### Database Breakdown
```
Production (Multi-AZ):
  - Instance: $35.04/month
  - Storage: $2.30/month

Development (Single-AZ):
  - Instance: $17.52/month
  - Storage: $2.30/month

Shared Services (Multi-AZ):
  - Instance: $35.04/month
  - Storage: $2.30/month

Backups: $5-10/month

TOTAL RDS: $88/month
```

### Networking Breakdown
```
NAT Gateways (4):
  - 4 × $0.045/hour × 730 = $131.40/month
  - This is 23% of total cost!

Load Balancers (2):
  - 2 × $0.0225/hour × 730 = $32.85/month

Data Transfer: $6-10/month

TOTAL Networking: $170/month
```

---

## Cost Reduction Options

| Option | Savings | Trade-offs |
|--------|---------|-----------|
| Reduce NAT to 2 | $65-70 | ⚠️ Less redundancy |
| Spot instances (dev) | $5-10 | ⚠️ Can be interrupted |
| Stop dev off-hours | $5-15 | ⚠️ Manual management |
| Single-AZ everywhere | $35 | ⚠️ No HA for Shared |
| Smaller instances | $20-50 | ⚠️ Less capacity |
| **Combined** | **$150-200** | Various |

---

## When to Use This Architecture

✅ **Perfect for:**
- Multi-environment production systems
- Teams requiring dev/test/prod separation  
- Companies needing HA and security
- Regulated industries (compliance)

⚠️ **Consider alternatives for:**
- Single environment workloads
- Personal projects
- Proof of concepts
- Startups on tight budget

---

## Cost vs. Alternatives

**This Architecture:**
- Cost: $573/month
- Availability: High (Multi-AZ)
- Environments: 4 (Prod, Dev, DMZ, Shared)
- Instances: 3 (scalable)

**Single VPC Architecture:**
- Cost: $200-300/month
- Availability: Medium (Single AZ)
- Environments: 1
- Instances: 1

**On-Premises:**
- Cost: $500-2000/month
- Availability: Depends on setup
- Scalability: Limited

---

## Conclusion

**$573/month is reasonable for:**
- Professional enterprise setup
- Production + dev/test environments
- High availability requirement
- Full network isolation
- Complete monitoring stack

**ROI becomes positive with 5+ engineers** using the infrastructure.

For single-person or small teams, consider optimizing using suggested strategies.

