# Getting Started - Complete Step-by-Step Guide

## For Complete Beginners (No Technical Background Required)

This guide explains EVERYTHING simply. No jargon.

---

## What You're Building

You're building a system that:
- Listens to sensors (temperature, GPS, etc.)
- Collects the data
- Displays it on a dashboard
- Sends you alerts when problems occur
- Updates all devices automatically

**Like having a command center for all your devices.**

---

## Step 0: Get What You Need (5 minutes)

### On Your Computer:
1. **Python** - Download from python.org
   - Just download and install (use all defaults)
   - Verify: Open command prompt, type `python --version`

2. **Git** - Download from git-scm.com
   - Just download and install (use all defaults)
   - Verify: Open command prompt, type `git --version`

3. **AWS CLI** - Install with: `pip install awscli`
   - Verify: Type `aws --version`

### In AWS:
1. Create free AWS account at aws.amazon.com
2. Go to IAM → Users → Security Credentials
3. Create an "Access Key" (copy the two values)

**Keep those Access Keys safe!**

---

## Step 1: Download The Code (2 minutes)

Open your command prompt/terminal and type:

```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-edge-iot
```

**What this did:** Downloaded all the code to your computer.

---

## Step 2: Install Python Libraries (3 minutes)

Stay in that folder and type:

```bash
pip install -r requirements.txt
```

**What this did:** Installed Python libraries that this project needs.

**Wait for it to finish** (might take a minute).

---

## Step 3: Tell Your Computer How to Talk to AWS (2 minutes)

Type:

```bash
aws configure
```

When prompted, enter:
- AWS Access Key ID: `YOUR_ACCESS_KEY_HERE`
- AWS Secret Access Key: `YOUR_SECRET_KEY_HERE`
- Default region: `us-east-1`
- Default output format: `json`

**What this did:** Set up your computer to communicate with AWS.

---

## Step 4: Create Everything in AWS (5 minutes)

Type:

```bash
cd terraform
terraform init
```

**Wait for it to finish**, then:

```bash
terraform apply
```

**When asked "Do you want to perform these actions?" type: `yes`**

**Wait for it to finish** (might take 2-3 minutes).

**What this did:** Created all the infrastructure in AWS:
- Message broker (like a mailbox for your devices)
- Database (stores sensor readings)
- Monitoring system (watches everything)
- Security (encrypts all data)

**You can now go back to the parent folder:**

```bash
cd ..
```

---

## Step 5: Register Your First Device (1 minute)

Type:

```bash
python3 scripts/provision_devices.py --device-id mysensor --device-type temperature-sensor
```

**What this did:**
- Created a device called "mysensor" in AWS
- Generated a security certificate for it
- Saved the certificate to your computer

**Your first device is now registered and ready!**

---

## Step 6: See Everything Working

### Check your devices in AWS Console:

1. Go to aws.amazon.com and login
2. Search for "IoT Core"
3. Click on "Manage" → "All devices"
4. You should see "mysensor"

### Watch your devices:

Type:

```bash
python3 scripts/monitor_fleet.py
```

This shows:
- How many devices are connected
- Last time data was received
- Any errors

---

## Step 7: Send Test Data

Create a file called `test_send.py`:

```python
from python.iot_client import IoTCoreClient

client = IoTCoreClient()

# Send a temperature reading
client.publish_message(
    topic="devices/mysensor/temperature",
    payload={
        "temperature": 25.5,
        "humidity": 60,
        "timestamp": "2024-01-15 10:30:00"
    }
)

print("Data sent successfully!")
```

Run it:

```bash
python3 test_send.py
```

If you see "Data sent successfully!" - **it worked!**

---

## Step 8: See Your Data in AWS Dashboard

1. Go to AWS Console
2. Search for "CloudWatch"
3. Click "Dashboards" on the left
4. Look for a dashboard with your project name
5. You should see graphs showing your data!

**You just sent real data through your IoT system!**

---

## What's Happening Behind The Scenes

```
Your Computer          Internet              AWS Cloud
─────────────         ────────             ─────────────
Your Device ─────────(Encrypted)──────→ IoT Core
                                           │
                                           ├─→ Save to Database
                                           │
                                           ├─→ Update Dashboard
                                           │
                                           ├─→ Check Rules
                                           │
                                           └─→ Send Alerts
```

---

## Common Issues & Solutions

### "Command not found: git"
**Solution:** Git is not installed. Download from git-scm.com and reinstall.

### "Command not found: python3"
**Solution:** Python is not installed. Download from python.org and reinstall.

### "AWS credentials not found"
**Solution:** Run `aws configure` again and enter your keys.

### "terraform: command not found"
**Solution:** Run this first: `pip install terraform`

### "Cannot connect to AWS"
**Solution:** Check your internet connection and AWS keys are correct.

---

## Next: Create More Devices

Want 100 sensors? Just repeat Step 5 with different device IDs:

```bash
python3 scripts/provision_devices.py --device-id sensor001 --device-type temperature-sensor
python3 scripts/provision_devices.py --device-id sensor002 --device-type temperature-sensor
python3 scripts/provision_devices.py --device-id gps001 --device-type gps-tracker
```

Each device gets its own certificate and can send data independently.

---

## Understanding The Cost

After free tier (usually lasts 1-2 months):

- **1-10 sensors:** $1-5/month
- **10-50 sensors:** $10-30/month
- **50-100 sensors:** $30-75/month
- **100+ sensors:** $75-250/month

Each sensor costs about $0.20-2.00 per month.

**Way cheaper than hiring someone to manage devices manually!**

---

## Congratulations!

You've successfully:
- Downloaded code
- Set up AWS infrastructure
- Created your first device
- Sent data to the cloud
- Monitored everything

**You're now ready to scale to hundreds or thousands of devices!**

---

**Next step: Go back to README.md and explore more features!**
