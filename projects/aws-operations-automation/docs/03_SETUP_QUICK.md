# Quick Setup - 5 Steps, 30 Minutes

## Step 1: Get AWS Credentials (5 Minutes)

Go to: **AWS Console → Click your name (top right) → Security Credentials**

```
1. Click "Access keys"
2. Click "Create New Access Key"
3. SAVE these (you'll only see them once):
   - Access Key ID: AKIA...
   - Secret Access Key: wJal...
4. Put them somewhere safe
```

---

## Step 2: Download Code (5 Minutes)

**Option A: Using Git (Recommended)**
```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-operations-automation
```

**Option B: Download ZIP**
1. Go to GitHub repo
2. Click "Code" (green button)
3. Click "Download ZIP"
4. Unzip and open terminal in that folder

---

## Step 3: Install (5 Minutes)

```bash
# Install Python packages
pip install -r requirements.txt

# Should complete in 2-3 minutes
# You'll see: "Successfully installed..."
```

---

## Step 4: Configure (5 Minutes)

```bash
# Tell AWS your credentials
aws configure

# It will ask for:
# AWS Access Key ID: (paste from Step 1)
# AWS Secret Access Key: (paste from Step 1)
# Default region: us-east-1
# Output format: json
```

Verify it works:
```bash
aws sts get-caller-identity
# Should show your account info
```

---

## Step 5: Create Config & Deploy (10 Minutes)

```bash
# Copy example config
cp config/automation_config.yaml.example config/automation_config.yaml

# Edit it (open in text editor)
# Change:
#   notifications.email: YOUR_EMAIL@gmail.com
#   schedules.start_time: 09:00
#   schedules.stop_time: 18:00

# Then deploy
cd terraform
terraform init
terraform apply
# Type: yes when asked
```

---

## Tag Your Servers

In AWS Console:
1. Go to: **EC2 → Instances**
2. Right-click a development server
3. Click: **Add tag**
4. Enter: `Key: Environment` `Value: Development`
5. Repeat for all dev/test servers

---

## Verify It Works

```bash
# Check logs
aws logs tail /aws/lambda/aws-operations-instance-scheduler --follow

# Should show your automation running
# Press Ctrl+C to stop
```

---

## Expected Results

✅ Servers start at 9 AM
✅ Servers stop at 6 PM
✅ Save $1,000+/month
✅ Email notifications sent
✅ No manual work needed

---

## If Something Fails

| Error | Fix |
|-------|-----|
| "aws not found" | pip install awscli |
| "No instances found" | Add tags in AWS Console |
| "Permission denied" | Run aws configure again |
| "Terraform not found" | pip install terraform OR brew install terraform |

---

## Success Checklist

- [ ] AWS credentials saved
- [ ] Code downloaded
- [ ] pip install completed
- [ ] aws configure completed
- [ ] Configuration file edited
- [ ] Servers tagged
- [ ] terraform apply completed
- [ ] Logs showing activity
- [ ] Email received

**All done? Congratulations!** 🎉

Your automation is now saving money!

---

**Next Step:** Read 04_MONITORING.md to learn how to check everything is working
