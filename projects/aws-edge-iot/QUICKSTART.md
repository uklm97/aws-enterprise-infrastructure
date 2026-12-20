# Quick Start - 15 Minutes

## Install Tools (5 minutes)

```bash
# Install Python packages
pip install -r requirements.txt

# Install Terraform (macOS)
brew install terraform

# Install AWS CLI
pip install awscli
```

## Configure AWS (3 minutes)

```bash
aws configure
# Enter your Access Key ID
# Enter your Secret Access Key
# Region: us-east-1
# Format: json
```

## Deploy (5 minutes)

```bash
# Deploy infrastructure
cd terraform
terraform init
terraform apply
# Type: yes
# Wait 2-3 minutes

# Back to parent folder
cd ..
```

## Register Device (1 minute)

```bash
python scripts/provision_devices.py \
  --device-id sensor-001 \
  --device-type temperature-sensor
```

## Send Test Data (1 minute)

```python
from python.iot_client import IoTCoreClient

client = IoTCoreClient()
client.publish_message(
    topic="devices/sensor-001/temperature",
    payload={"temperature": 25.5}
)
print("Data sent!")
```

## Verify It Works

```bash
# Check device is registered
aws iot list-things

# Monitor logs
aws logs tail /aws/iot/aws-edge-iot --follow

# Run tests
pytest python/tests.py -v
```

## See Your Data

```bash
# Method 1: AWS Console
# https://console.aws.amazon.com/iotcore
# Manage → All Devices → sensor-001

# Method 2: Command line
aws iot describe-thing --thing-name sensor-001

# Method 3: Monitor script
python scripts/monitor_fleet.py

# Method 4: Check database
aws dynamodb scan --table-name aws-edge-iot-devices
```

---

**Done! You now have a working IoT platform.**

Next: Read IMPLEMENTATION.md for detailed troubleshooting and operations.
