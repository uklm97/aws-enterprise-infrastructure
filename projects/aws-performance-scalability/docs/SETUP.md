# Step-by-Step Setup Guide

## Before You Start

You need:
1. An AWS account (create at aws.amazon.com)
2. Python installed (python.org)
3. AWS CLI installed (`pip install awscli`)
4. Terraform installed (terraform.io)

## Step 1: Configure AWS

```bash
aws configure
```

It will ask:
```
AWS Access Key ID: [paste your key]
AWS Secret Access Key: [paste your secret]
Default region name: us-east-1
Default output format: json
```

Get your keys from: AWS Console → IAM → Users → Your User → Security Credentials

## Step 2: Get the Code

```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-performance-scalability
```

## Step 3: Install Python Libraries

```bash
pip install -r requirements.txt
```

This installs:
- boto3 (AWS API)
- requests (HTTP testing)
- PyYAML (read config files)
- Other utilities

## Step 4: Check Your Setup

```bash
# Test AWS access
aws s3 ls
# Should list your buckets (or be empty, that's fine)

# Test Python
python -c "import boto3; print('OK')"
# Should print: OK
```

If anything fails, go back and fix it. Don't continue until both work.

## Step 5: Create AWS Resources

```bash
cd terraform

# Download AWS provider
terraform init
# Should print: Terraform has been successfully configured

# See what will be created
terraform plan
# Shows all the stuff that will be created on AWS

# Actually create it
terraform apply
# Shows a prompt, type: yes
```

**Wait 2-3 minutes** while it creates everything.

You'll see:
```
Apply complete! Resources: 10 added

Outputs:
load_balancer_dns = "app-nlb-123.us-east-1.elb.amazonaws.com"
access_url = "http://app-nlb-123.us-east-1.elb.amazonaws.com/"
asg_name = "app-asg-20240115"
```

**Save this output!** You need it next.

## Step 6: Verify It's Running

Open in browser:
```
http://[the access_url from step 5]
```

You should see:
```
AWS Performance & Scalability Framework
Application is running on ip-172-31-X-X.ec2.internal
Timestamp: [date and time]
```

Great! It's working.

## Step 7: Run a Load Test

```bash
# Go back to main directory
cd ..

# Run the test
python scripts/load_test_runner.py
```

It will:
1. Send 100 fake requests
2. Measure response times
3. Calculate statistics
4. Show you a report

You'll see:
```
==============================================================
LOAD TEST RESULTS SUMMARY
==============================================================

Total Requests: 100
Successful: 98
Failed: 2
Success Rate: 98.00%
Throughput: 25.50 req/s
Avg Response Time: 0.039s
P95 Response Time: 0.065s
P99 Response Time: 0.089s
```

## Step 8: Watch It Scale

```bash
# See how many servers you have
aws autoscaling describe-auto-scaling-groups \
  --auto-scaling-group-names app-asg \
  --query 'AutoScalingGroups[0].DesiredCapacity'
# Should be: 5
```

Go to AWS Console:
1. Services → CloudWatch
2. Click "Dashboards"
3. Find "aws-performance-scalability" or similar
4. Watch the CPU and instance count

You'll see it goes up and down.

## Step 9: Run All Tests

Make sure the Python code works:

```bash
python -m pytest tests/ -v
```

Should show:
```
15 passed in 0.49 seconds
```

If any fail, something is wrong. Debug before continuing.

## Step 10: Check Your Email

Look for AWS alerts. You should have gotten emails about:
- Instances launching
- Scaling activities
- Alarms being created

It's working.

## Done!

You now have:
- ✅ Automatic scaling set up
- ✅ Load balancer running
- ✅ 5 servers running
- ✅ Monitoring working
- ✅ Tests passing

## Configuration

You can customize things:

### Change Min/Max Servers

Edit `terraform/variables.tf`:
```hcl
variable "min_size" {
  default = 2  # Change to 1 or 10, etc
}

variable "max_size" {
  default = 20  # Change to 50, etc
}
```

Then:
```bash
cd terraform
terraform apply
```

### Change CPU Target

Edit `terraform/variables.tf`:
```hcl
variable "cpu_target" {
  default = 70  # Scale at 70% CPU. Change to 50 or 80
}
```

Then redeploy.

### Change Instance Type

Edit `terraform/variables.tf`:
```hcl
variable "instance_type" {
  default = "t3.medium"  # Change to t3.small, t3.large, etc
}
```

Then redeploy.

## Cleanup (Delete Everything)

If you want to stop paying (delete all AWS resources):

```bash
cd terraform
terraform destroy
# Type: yes

# Wait 2-3 minutes
# Everything is gone
```

## If Something Breaks

### Check if instances are running
```bash
aws ec2 describe-instances --query 'Reservations[].Instances[].State.Name'
# Should show: running, running, running...
```

### Check if load balancer works
```bash
curl http://[your access_url]
# Should show the app
```

### Check CloudWatch logs
AWS Console → CloudWatch → Logs → Look for errors

### Restart everything
```bash
cd terraform
terraform destroy  # Delete it
terraform apply    # Recreate it
```

## Money Check

Check how much you're being charged:

AWS Console → Billing → Costs

You should see:
- EC2 instances: ~$30 (5 servers)
- Elastic Load Balancer: ~$20
- Data Transfer: ~$10

If it's much higher, something is wrong.

## Common Issues

**Load test shows errors?**
- Wait 60 seconds for instances to fully boot
- Try again

**Can't connect to load balancer?**
- Verify security groups allow port 80
- Check if instances are healthy

**Costs too high?**
- Lower max_size in terraform
- Use smaller instance type (t3.small)
- Destroy and redeploy

---

That's it! You're done.
