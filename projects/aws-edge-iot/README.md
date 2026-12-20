# AWS Edge IoT Platform

A production-ready IoT platform for connecting, provisioning, and managing edge devices at scale.

## What Does This Do?

- **Connects Devices** - 100+ sensors, trackers, monitors send data to AWS
- **Receives Data** - Devices send readings (temperature, GPS, metrics)
- **Processes Data** - AWS automatically processes, stores, analyzes
- **Monitors** - Real-time dashboards show device status
- **Sends Alerts** - Instant notifications when issues occur
- **Updates Devices** - Push firmware updates to all devices at once
- **Stores History** - Keep all data forever for analysis

## Real Example

Temperature sensor in warehouse sends data:
```
Device: "It's 25°C in Warehouse A"
  ↓
AWS: Receives data securely
  ↓
Checks: "Temperature normal? YES"
  ↓
You see: Dashboard shows "Warehouse A: 25°C ✓"
  ↓
History: Data saved for trends and analysis
```

## How It Works

```
Devices (100+)         AWS IoT Cloud          You See
──────────────         ─────────────          ─────────
Sensor #1  ────┐
Sensor #2  ────┤      IoT Core        Kinesis    Dashboard
Sensor #3  ────┼─────(Hub/Security)   DynamoDB   Real-time
...            │                      CloudWatch  Alerts
Sensor #N  ────┘                      S3         History
           MQTT/TLS                   Analyze
```

## Code That Exists

### Python SDK (python/ folder)
- `iot_client.py` - Connect devices, send messages
- `device_provisioning.py` - Register new devices, generate certificates
- `fleet_manager.py` - Monitor all devices
- `analytics.py` - Analyze data
- `tests.py` - Verify everything works

### Infrastructure (terraform/ folder)
- `main.tf` - Creates AWS resources (IoT Core, Kinesis, DynamoDB, etc)
- `variables.tf` - Configuration settings
- `terraform.tfvars` - Your custom values

### Scripts (scripts/ folder)
- `deploy.sh` - Deploy everything
- `provision_devices.py` - Add new devices
- `monitor_fleet.py` - Monitor devices

### Device Management (device-management/ folder)
- `device_registry.py` - Register/manage devices
- `ota_updates.py` - Update firmware on all devices

### Configuration (config/ folder)
- `device_config.yaml` - Device settings
- `iot_policy.json` - Security rules

## How to Use It

### 1. Install & Configure

```bash
pip install -r requirements.txt
aws configure
```

### 2. Deploy Infrastructure

```bash
cd terraform
terraform init
terraform apply
```

### 3. Register Your First Device

```bash
python scripts/provision_devices.py --device-id sensor-001
```

### 4. Send Test Data

```bash
python -c "
from python.iot_client import IoTCoreClient
client = IoTCoreClient()
client.publish_message(
    topic='devices/sensor-001/temperature',
    payload={'temperature': 25.5}
)
print('Data sent!')
"
```

## How to Test It

```bash
# Check infrastructure
aws iot describe-endpoint

# List devices
aws iot list-things

# Monitor logs
aws logs tail /aws/iot/aws-edge-iot --follow

# Run tests
pytest python/tests.py -v
```

## How to Check It Works

**Method 1: AWS Console**
- Go to: https://console.aws.amazon.com/iotcore
- Click "Manage" → "All Devices"
- Should see your device listed

**Method 2: Command Line**
```bash
aws iot list-things
aws iot describe-thing --thing-name sensor-001
```

**Method 3: Monitor Script**
```bash
python scripts/monitor_fleet.py
```

**Method 4: Check Data**
```bash
aws dynamodb scan --table-name aws-edge-iot-devices
```

## Real Data Flow

```
Device → (TLS encrypted) → IoT Core
                            ↓
                     Verify certificate
                            ↓
                     Process rules
                            ↓
              ┌─────────────┼─────────────┐
              ↓             ↓             ↓
           Kinesis      DynamoDB         S3
           (real-time)  (latest data)    (archive)
                            ↓
                       Your Dashboard
```

## Scaling

| Scale | Devices | Time | Cost |
|-------|---------|------|------|
| Small | 1-10 | 1 hour | $5-10/mo |
| Medium | 10-100 | 2-4 hrs | $50-100/mo |
| Large | 100-1000 | 1-2 days | $200-500/mo |
| Enterprise | 1000+ | 1-2 wks | $1000+/mo |

Supports **1,000,000+ concurrent device connections**.

## Security

- X.509 Certificates (unique per device)
- TLS 1.2+ encryption
- IAM policies (fine-grained access)
- CloudTrail logging (audit trail)
- Automatic certificate rotation
- Private VPC endpoints available

## Project Structure

```
aws-edge-iot/
├─ python/           (SDK & applications)
├─ terraform/        (AWS infrastructure)
├─ scripts/          (Deployment tools)
├─ device-management/(Device operations)
├─ edge-functions/   (Edge computing)
├─ config/           (Configuration)
└─ requirements.txt  (Dependencies)
```

## GitHub

https://github.com/uklm97/aws-enterprise-infrastructure/tree/main/projects/aws-edge-iot

**All code is public and free to use.**

---

## Next: Read IMPLEMENTATION.md for detailed step-by-step guide
