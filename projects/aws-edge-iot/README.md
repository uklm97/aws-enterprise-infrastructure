# AWS Edge Computing & IoT Platform

A comprehensive, production-ready AWS edge computing and IoT platform that provides IoT device management, edge computing capabilities, and real-time data processing.

**Version:** 1.1.0 | **Status:** ✅ Production Ready | **Updated:** Dec 20, 2026

## 🎯 Overview

This project provides a complete, enterprise-grade IoT and edge computing solution:

- **IoT Device Management** - AWS IoT Core device provisioning
- **Device Provisioning** - Automated certificate generation
- **Fleet Management** - Device fleet monitoring
- **Edge Computing** - Lambda@Edge and CloudFront functions
- **Real-time Data Processing** - IoT Analytics and Kinesis
- **Device Security** - X.509 certificate authentication
- **OTA Updates** - Firmware and configuration updates
- **Cloud Monitoring** - CloudWatch metrics

## 📁 Project Structure

```
aws-edge-iot/
├── python/                # Python IoT SDK
│   ├── iot_client.py              # IoT Core
│   ├── device_provisioning.py      # Provisioning
│   ├── fleet_manager.py            # Fleet Mgmt
│   ├── analytics.py                # Analytics
│   └── tests.py                    # Tests
├── terraform/             # Infrastructure
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── terraform.tfvars
├── edge-functions/        # Edge Code
│   ├── cloudfront_function.js
│   └── lambda_edge_handler.py
├── device-management/     # Device Mgmt
│   ├── device_registry.py
│   └── ota_updates.py
├── config/                # Configuration
│   ├── device_config.yaml
│   └── iot_policy.json
└── scripts/               # Deployment
    ├── deploy.sh
    ├── provision_devices.py
    └── monitor_fleet.py
```

## 🚀 Quick Start

### Prerequisites
- AWS Account & AWS CLI v2+
- Python 3.8+
- Terraform 1.0+

### Installation

```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-edge-iot
pip install -r requirements.txt
aws configure
cd terraform
terraform init
terraform apply
```

## 🔧 Core Features

### Device Management
```python
from python.iot_client import IoTCoreClient
client = IoTCoreClient()
client.create_thing("sensor-001")
devices = client.list_things()
client.publish_message("devices/sensor-001/telemetry", {"temp": 25.5})
```

### Device Provisioning
```python
from python.device_provisioning import DeviceProvisioner
provisioner = DeviceProvisioner()
result = provisioner.provision_device("sensor-001", "temperature-sensor")
```

### Fleet Management
```bash
python3 scripts/monitor_fleet.py --interval 30
```

### OTA Updates
```python
from device_management.ota_updates import OTAUpdateManager
ota = OTAUpdateManager()
update = ota.create_ota_update("firmware-v2", targets)
```

## 🧪 Testing

```bash
python3 -m pytest python/tests.py -v
python3 scripts/provision_devices.py --device-id test --device-type sensor
```

## 🔒 Security

- X.509 Certificates per device
- TLS 1.2+ encryption
- IAM policies for access control
- Topic-based message restrictions
- Certificate rotation support

## 📈 Cost (1000 devices/month)

| Service | Cost |
|---------|------|
| IoT Core | $150 |
| Analytics | $100 |
| Storage | $50 |
| Total | **$375** |

## 📚 Resources

- [AWS IoT Core](https://docs.aws.amazon.com/iot/)
- [Device SDK](https://github.com/aws/aws-iot-device-sdk-python)
- [Lambda@Edge](https://docs.aws.amazon.com/lambda/latest/dg/lambda-edge.html)

## 📝 Changelog

### v1.1.0 (Dec 2026)
✅ Terraform infrastructure  
✅ Python SDK  
✅ Device provisioning  
✅ Fleet management  
✅ OTA updates  
✅ Full documentation  
✅ Unit tests  

---

**Version:** 1.1.0 | December 20, 2026
