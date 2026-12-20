# Auto-Scaling Web App on AWS

## What This Does

**Your servers automatically grow and shrink based on how many people are using your app.**

When traffic is low: 2 servers (cheap)  
When traffic is high: 20 servers (can handle anything)  
You only pay for what you use.

It also:
- Tests your app with fake traffic to find breaking points
- Monitors performance 24/7
- Alerts you if something breaks
- Replaces dead servers automatically

## Why Use This?

**Problem:** "My app crashes when too many people use it"  
**Solution:** This automatically adds servers when needed

**Problem:** "I'm paying for 20 servers even though I only use 5"  
**Solution:** This scales down when traffic is low

**Problem:** "I don't know if my app can handle Black Friday"  
**Solution:** Run a load test to find out before it happens

---

## Quick Start

### 1. Install (5 minutes)
```bash
# Get the code
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-performance-scalability

# Install requirements
pip install -r requirements.txt

# Configure AWS
aws configure
# (Enter your AWS credentials)
```

### 2. Deploy (5 minutes)
```bash
cd terraform
terraform init
terraform apply
# Type: yes
```

Done. You now have:
- A load balancer
- 5 servers running
- Auto-scaling set up
- Monitoring active

### 3. Test (2 minutes)
```bash
python scripts/load_test_runner.py
```

You get a report showing how well your app performs.

---

## See It Working

**Get your app URL:**
```bash
cd terraform
terraform output access_url
```

**Open in browser:**
Your app is there, served by the load balancer.

**Watch it scale:**
AWS Console → CloudWatch → Dashboards  
Watch the CPU and server count go up and down.

---

## Documentation

| File | What It Tells You |
|------|-------------------|
| docs/README.md | What this project is and how it works |
| docs/SETUP.md | Step-by-step installation |
| docs/AWS-RESOURCES.md | What gets created on AWS |
| docs/USAGE.md | How to use it after deployment |

**Start here:** Read `docs/README.md`

---

## How Much Does It Cost?

Minimum (2 servers): ~$35/month  
Normal (5 servers): ~$65/month  
Maximum (20 servers): ~$180/month

You only pay for what you use. Auto-scaling saves money.

---

## What Gets Created?

- **Load Balancer** - Splits traffic between servers (~$20/month)
- **5 Servers** - Running your app (~$30/month for 5)
- **Auto-Scaling** - Adds/removes servers automatically (included)
- **Monitoring** - CloudWatch dashboards and alerts (~$5/month)
- **Security** - Firewalls and permissions (included)

---

## How Auto-Scaling Works

```
Every 5 minutes:
  Check average CPU usage
  
If CPU > 70%:
  Add server
  
If CPU < 50%:
  Remove server
  
Load balancer automatically routes to new servers
No downtime. No manual work.
```

Real example:
```
9 AM:  100 people → 2 servers → $5/day
Noon: 2000 people → 15 servers (automatically) → Can handle it
6 PM: 100 people → 2 servers (automatically) → $5/day
```

---

## Tests

```bash
python -m pytest tests/ -v
# Result: 15/15 passing ✅
```

All the Python code is tested and working.

---

## Common Questions

**Q: Will my site go down?**  
A: No. Broken servers get replaced automatically. Load balancer only sends traffic to working servers.

**Q: Can I change the settings?**  
A: Yes. Edit config files and redeploy.

**Q: What if traffic is very low?**  
A: It scales down to 2 servers. You pay ~$35/month.

**Q: What if I get a traffic spike?**  
A: It scales up. You pay more that month but it doesn't crash.

**Q: Can I test before deploying to production?**  
A: Yes. Run `python scripts/load_test_runner.py` to see how many users it can handle.

**Q: What if something breaks?**  
A: Check AWS CloudWatch. Run `terraform apply` to fix.

---

## Next Steps

1. Read `docs/README.md` - Understand what this does
2. Follow `docs/SETUP.md` - Get it running
3. Run a load test - See how it works
4. Watch CloudWatch - See servers scale
5. Read `docs/USAGE.md` - How to use it daily

---

## Files

| File | Purpose |
|------|---------|
| python/aws_client.py | Talk to AWS API |
| python/load_tester.py | Send fake traffic |
| python/performance_analyzer.py | Analyze results |
| terraform/main.tf | Create AWS resources |
| terraform/variables.tf | Configuration |
| terraform/user_data.sh | Setup servers |
| config/*.yaml | Test/scaling settings |
| scripts/deploy.py | Deployment automation |
| scripts/load_test_runner.py | Run load tests |
| tests/*.py | Unit tests (15/15 passing) |

---

## Get Started

```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-performance-scalability
pip install -r requirements.txt
aws configure
cd terraform && terraform init && terraform apply
# That's it!
```

Then read `docs/SETUP.md` for detailed instructions.

---

## Support

- Check `docs/README.md` for how it works
- Check `docs/SETUP.md` for installation issues
- Check `docs/AWS-RESOURCES.md` for what gets created
- Check `docs/USAGE.md` for how to use it daily
- Check AWS CloudWatch for errors/alerts
- Run tests: `pytest tests/ -v`

---

**In one sentence:** Auto-scaling servers that grow and shrink with your traffic, so your app never crashes and you never overpay.
