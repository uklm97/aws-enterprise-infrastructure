# What This Project Does (In Plain English)

## The Problem

You have a website or app. Some days it's slow. Sometimes it crashes when lots of people use it.

You don't know:
- How much traffic can it handle?
- When will it break?
- How many servers do I need?
- Is my setup actually working?

## The Solution

This project is an **autopilot for your servers**. Here's what it does:

### 1. Auto-Scaling (The Main Thing)
Your servers automatically get added or removed based on how busy they are.

```
Normal day: 3 servers running fine
Super busy day: Automatically 10 servers
Slow day: Automatically back to 3 servers
You: Do nothing. It just works.
```

### 2. Load Testing (Making Sure It Works)
You can test your website by bombarding it with fake traffic.

```
Test: "Can you handle 1000 people at the same time?"
  
System tells you:
  ✓ 1000 people: Works fine
  ✗ 5000 people: Breaks
  
Result: You know exactly when it will break
```

### 3. Monitoring (Knowing What's Happening)
You get alerts:
- "Hey! CPU is at 85%, servers are struggling"
- "A server went down, we fixed it"
- "Memory is running low!"

---

## How It Works

### Setup (Once)
```bash
pip install -r requirements.txt
aws configure
cd terraform
terraform apply
# That's it. Done.
```

### Running (Automatic)
1. Your app gets traffic
2. System measures CPU usage
3. CPU high? Add servers automatically
4. CPU low? Remove servers automatically
5. Load balancer spreads traffic
6. No downtime. No manual work.

### Testing
```bash
python scripts/load_test_runner.py

You get:
  - Total requests: 100
  - Success rate: 98%
  - Response time: 0.05 seconds
  - P95 time: 0.08 seconds
  - P99 time: 0.12 seconds
  - Can handle: 25 requests/second
```

---

## Real Examples

### Black Friday Sale
```
9 AM - 100 visitors
  → 2 servers ($5/day)
  
Noon - 2000 visitors (peak)
  → 15 servers automatically
  → Still fast, no crash
  
6 PM - 100 visitors
  → Back to 2 servers ($5/day)

Result: Handled 20x traffic, didn't crash, saved money
```

### Finding Problems
```
Load test: 1000 people

Results show:
  - CPU: 95% (Too high!)
  - Response time: 2 seconds (Slow!)
  - Failures: 50 (Bad!)

Action: Optimize database

Retest: All good now!

Benefit: Know before going live
```

---

## Cost

### How Much?

Minimum:
```
2 servers: $12/month
Load balancer: $20/month
Monitoring: $5/month
Total: $37/month
```

Normal:
```
5 servers: $30/month
Load balancer: $20/month
Monitoring: $5/month
Total: $55/month
```

Busy times:
```
20 servers: $120/month
Load balancer: $20/month
Monitoring: $5/month
Total: $145/month
```

**You only pay for servers you use.**

---

## Getting Started

```bash
# 1. Install
pip install -r requirements.txt
aws configure

# 2. Deploy
cd terraform
terraform init
terraform apply
# Type: yes

# 3. Test
python scripts/load_test_runner.py

# 4. Watch AWS CloudWatch dashboard
# See CPU go up and down
# See servers being added/removed
```

---

## Files

| File | Purpose |
|------|---------|
| `python/aws_client.py` | Talk to AWS |
| `python/load_tester.py` | Send fake traffic |
| `python/performance_analyzer.py` | Analyze results |
| `terraform/main.tf` | Create AWS resources |
| `config/autoscaling_config.yaml` | Min/max servers |
| `config/load_testing_config.yaml` | Test settings |

---

## Common Questions

**Q: Will my site go down?**  
A: No. Servers die → new ones start automatically

**Q: Can I change settings?**  
A: Yes. Edit YAML files and redeploy.

**Q: How do I know if it works?**  
A: Look at CloudWatch. You'll see servers scale up/down.

**Q: Can I turn this off?**  
A: Yes. `terraform destroy`

**Q: What if something breaks?**  
A: Check AWS CloudWatch logs. Run tests again.

---

## In One Sentence

**Software that automatically adds or removes servers based on traffic, so your app never crashes and you never overpay.**

---

## Next Steps

1. Read SETUP.md for step-by-step instructions
2. Run deployment
3. Run load test
4. Watch CloudWatch
5. Done
