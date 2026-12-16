# AWS Landing Zone - Cost Summary

## 💰 Estimated Monthly Costs

| Service | Usage | Cost/Month | Notes |
|---------|-------|-----------|-------|
| **CloudTrail** | ~3M events | $10 | Multi-region audit logging |
| **AWS Config** | ~100 config items | $15 | Compliance monitoring |
| **S3 Storage** | ~50GB logs | $5 | Encrypted, versioned |
| **SNS** | ~100 notifications | $0 | Within free tier |
| **CloudWatch** | Logs + Dashboards | $5 | 30-day retention |
| **CloudWatch Events** | 100s of rules | $0 | Within free tier |
| **IAM** | Unlimited | $0 | No charge |
| **Organizations** | Unlimited | $0 | No charge |
| **Budget Alerts** | 2 notifications | $0 | Free feature |
| | **TOTAL** | **~$35/month** | Excluding optional services |

---

## 📊 Cost Analysis

### Minimal Configuration (Dev/Test)
- **Cost**: $20-30/month
- **Use Case**: Development and testing

### Standard Configuration (Production)
- **Cost**: $35-50/month
- **Use Case**: Most production deployments

### Enhanced Configuration (Enterprise)
- **Cost**: $50-100/month
- **Use Case**: Large enterprises with high compliance

---

## 🧮 Cost Calculation

### CloudTrail (~$10/month)
```
Pricing: $0.10 per 100,000 events (after 100K free)
Usage: ~3M events/month typical
Calculation: (3M - 100K) / 100K × $0.10 = $9
```

### AWS Config (~$15/month)
```
Pricing: $0.001 per config item/month
Usage: ~100-150 config items
Calculation: 125 items × $0.001 + rule evaluations = $15
```

### S3 Storage (~$5/month)
```
Pricing: $0.023 per GB (us-east-1)
Usage: ~50GB in first month
Calculation: 50 GB × $0.023 + versioning = $5
```

---

## 💡 Cost Optimization Tips

### 1. Reduce Log Retention
```terraform
# From 30 days to 7 days
log_retention_days = "7"  # Saves ~70%
```

### 2. Disable Unused Data Events
```terraform
# Disable Lambda events if not used
# Cost Impact: Saves ~$2-3/month
```

### 3. Use S3 Intelligent Tiering
```
# Auto-move old logs to cheaper tiers
# Cost Impact: Saves ~40% on S3
```

### 4. Consolidate Accounts
```
# Share central logging account
# Single account: $35/month
# 5 accounts: $60/month
```

---

## 📈 Scaling Costs

| Accounts | Estimated Cost |
|----------|-----------------|
| 1 | $35/month |
| 5 | $60/month |
| 10 | $85/month |
| 20 | $135/month |

---

## 💳 Best Practices

1. **Enable Cost Explorer** for cost tracking
2. **Set Up Anomaly Detection** for unusual spending
3. **Tag Resources** for cost allocation
4. **Monitor Budgets** via CloudWatch dashboards

---

## ⚠️ High-Cost Scenarios

- Extended Retention (90 days): 3x higher
- Multi-region Trails: Multiplies CloudTrail costs
- Data Events: Increases costs significantly
- Multiple Accounts: Each adds ~$5-10/month

---

**Next**: See DEPLOY_STEPS.md to begin deployment.
