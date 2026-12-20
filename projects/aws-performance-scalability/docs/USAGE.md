# How to Use This Day-to-Day

## After It's Deployed

You have a running auto-scaling app. What now?

## Check It's Running

```bash
cd terraform
terraform output access_url
# Open in browser
```

You should see your app.

## Monitor Performance

AWS Console → CloudWatch → Dashboards

You see:
- CPU usage
- Server count
- Network traffic
- Errors
- Response times

**Good signs:**
- CPU 20-60%
- Servers scaling smoothly
- Low error rate

**Bad signs:**
- CPU constantly 80%+
- Servers flapping (rapidly scaling)
- Lots of errors

## Run Load Tests

Before releasing anything:

```bash
python scripts/load_test_runner.py
```

It tells you:
- Requests handled
- Response time
- P95/P99 times
- Failures

**Good:**
- Success rate > 95%
- Average response < 1 sec
- Throughput > 10 req/sec

**Bad:**
- Success rate < 95%
- Response time > 2 sec
- Failures > 5

## Check Costs

AWS Console → Billing → Costs

Should be:
- EC2: ~$30-120
- Load Balancer: ~$20
- Other: ~$15
- **Total: $65-155/month**

## Handle Alerts

You'll get emails when:
- CPU high
- Server died
- Memory low

**What to do:**
- Check CloudWatch dashboard
- See if something changed
- If serious: Run `terraform apply` to fix

## Make Changes

### Add More Servers
```bash
# Edit terraform/variables.tf
# Change: max_size = 50 (was 20)
cd terraform
terraform apply
```

### Use Faster Servers
```bash
# Edit terraform/variables.tf
# Change: instance_type = "t3.large" (was t3.medium)
cd terraform
terraform apply
```

### Change Scaling Trigger
```bash
# Edit terraform/variables.tf
# Change: cpu_target = 50 (was 70)
cd terraform
terraform apply
```

## Save Money (Scale Down at Night)

```bash
# Reduce to 2 servers
aws autoscaling update-auto-scaling-group \
  --auto-scaling-group-name app-asg \
  --desired-capacity 2

# Restore to 5 servers
aws autoscaling update-auto-scaling-group \
  --auto-scaling-group-name app-asg \
  --desired-capacity 5
```

Saves ~$100/month.

## Debug Problems

**App is Slow:**
1. Run load test
2. Check CloudWatch logs
3. See if CPU is high
4. Optimize code or add servers

**Servers Keep Dying:**
1. SSH in and check logs
2. Find what's crashing
3. Fix it
4. Redeploy

**Costs Too High:**
1. Check server count
2. Scale down
3. Use smaller instances
4. Optimize app

**Can't Connect:**
1. Check if load balancer exists
2. Check target health
3. Redeploy if broken

## Regular Tasks

**Weekly:**
- Check CloudWatch
- Run load test
- Review costs

**Monthly:**
- Optimize settings
- Review trends

**Before Release:**
- Run load test
- Check auto-scaling works
- Monitor 1 hour after

## Optimization Tips

**Faster:**
- Add database indexes
- Cache more
- Compress responses
- Use CDN

**Cheaper:**
- Scale down at night
- Use smaller instances
- Reserved instances (30% off)

**Reliable:**
- Better health checks
- More redundancy
- Good error handling

## Common Commands

```bash
# See servers
aws ec2 describe-instances

# Check ASG
aws autoscaling describe-auto-scaling-groups --auto-scaling-group-names app-asg

# Scaling history
aws autoscaling describe-scaling-activities --auto-scaling-group-name app-asg

# Manual scale
aws autoscaling set-desired-capacity --auto-scaling-group-name app-asg --desired-capacity 10

# View alarms
aws cloudwatch describe-alarms

# Run load test
python scripts/load_test_runner.py
```

## That's It

After deployment, you:
1. Watch CloudWatch
2. Run tests when releasing
3. Adjust settings if needed
4. Monitor costs

It mostly just works.
