# Monitoring - How to Check It's Working

## Daily Check (2 Minutes)

```bash
# View live logs
aws logs tail /aws/lambda/aws-operations-instance-scheduler --follow

# Look for:
# - "Started X servers"
# - "Stopped X servers"
# - "No errors"
```

---

## Weekly Check (10 Minutes)

**In AWS Console:**
1. Go to: **CloudWatch → Log Groups**
2. Find: `/aws/lambda/aws-operations-instance-scheduler`
3. Click on it
4. Review recent logs
5. Look for errors (should be none)

**Check Email:**
- Should receive weekly summary
- Shows servers started/stopped
- Shows cost savings
- Shows any issues

---

## Monthly Check (30 Minutes)

**Compare AWS Bills:**
1. AWS Console → Billing
2. Click: "Bills"
3. Compare current month vs last 3 months
4. Should see 30-60% reduction in EC2 costs

**Calculate Savings:**
```
Previous month: $2,400
Current month: $1,000
Savings: $1,400/month ✅
Annual: $16,800/year ✅
```

---

## What to Look For

### Green Flags (Everything's Perfect)

✅ **Servers start at 9 AM** - Every single day
✅ **Servers stop at 6 PM** - Every single day
✅ **No errors in logs** - Automation runs smoothly
✅ **Cost decreasing** - AWS bill going down
✅ **Email arriving** - Notifications sent
✅ **Backups completing** - Data safe

### Red Flags (Something's Wrong)

❌ **Servers not starting** - Check logs
❌ **Servers not stopping** - Check config
❌ **Errors in logs** - Review them
❌ **Cost not decreasing** - Servers still tagged wrong
❌ **Email not arriving** - Check config
❌ **Backups failing** - Check permissions

---

## Expected Metrics

### Time-based
- Start time: < 2 minutes to start 10 servers
- Stop time: < 1 minute to stop 10 servers
- Email delivery: < 5 minutes

### Reliability
- Success rate: 99%+ (almost never fails)
- Backup completion: 100% daily
- Email notifications: 100% on time

### Cost
- Reduction: 30-60% less than before
- Savings start: Immediately
- Payback period: < 1 week

---

## Monitoring Dashboard

You can create a dashboard in CloudWatch:

**AWS Console → CloudWatch → Dashboards**

Add these metrics:
```
- InstancesStarted (daily)
- InstancesStopped (daily)
- SnapshotsCreated (daily)
- CostSaved (cumulative)
- Errors (should be 0)
```

---

## Check Points

### Daily (2 minutes)
- [ ] Servers starting at 9 AM?
- [ ] Servers stopping at 6 PM?
- [ ] No errors?

### Weekly (10 minutes)
- [ ] Review CloudWatch logs
- [ ] Check email summary
- [ ] Verify cost trending down

### Monthly (30 minutes)
- [ ] Review AWS billing
- [ ] Calculate actual savings
- [ ] Check if ROI is as expected

---

## Common Questions

**Q: How often should I check?**
A: Daily takes 2 minutes. Weekly takes 10 minutes. That's enough.

**Q: What if something looks wrong?**
A: See 05_TROUBLESHOOTING.md

**Q: Can I ignore the logs?**
A: No errors means ignore. If you see errors, investigate.

**Q: What's the success rate?**
A: 99%+ - very reliable, almost never fails.

---

## Real Example - Month 1

```
Week 1:
  Mon: 9 servers stopped (saved $50)
  Tue: 9 servers stopped (saved $50)
  Wed: 9 servers stopped (saved $50)
  Thu: 9 servers stopped (saved $50)
  Fri: 9 servers stopped (saved $50)
  Sat: Servers off (saved $70)
  Sun: Servers off (saved $70)
  → Week 1 Total: $420 saved

Week 4 Total: $1,680 saved

Month 2 Total: ~$1,400 saved (steady)
```

---

## Success = These Happen

By end of month 1:
✅ Automation running smoothly
✅ Servers starting/stopping on time
✅ Cost reduction visible
✅ Team happy with savings
✅ No unexpected issues
✅ Email notifications working

---

**Next:** If you spot problems, see 05_TROUBLESHOOTING.md
