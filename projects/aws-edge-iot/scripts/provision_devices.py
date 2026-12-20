#!/usr/bin/env python3
"""
Device Provisioning Script
Provisions IoT devices and generates certificates
"""

import sys
import json
import argparse
import logging
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from python.device_provisioning import DeviceProvisioner
from python.iot_client import IoTCoreClient

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Main provisioning function."""
    parser = argparse.ArgumentParser(
        description="Provision IoT devices"
    )
    parser.add_argument(
        "--device-id",
        required=True,
        help="Device ID"
    )
    parser.add_argument(
        "--device-type",
        required=True,
        help="Device type"
    )
    parser.add_argument(
        "--region",
        default="us-east-1",
        help="AWS region"
    )
    parser.add_argument(
        "--output-dir",
        default="./device-certs",
        help="Output directory for certificates"
    )

    args = parser.parse_args()

    try:
        # Initialize provisioner
        provisioner = DeviceProvisioner(region_name=args.region)

        # Provision device
        logger.info(f"Provisioning device: {args.device_id}")
        result = provisioner.provision_device(
            device_name=args.device_id,
            device_type=args.device_type,
            attributes={
                "provisioned_by": "provision_devices.py",
                "provisioned_at": __import__('datetime').datetime.utcnow().isoformat()
            }
        )

        # Create output directory
        output_path = Path(args.output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        # Save certificates
        cert_file = output_path / f"{args.device_id}-cert.pem"
        key_file = output_path / f"{args.device_id}-private.key"
        config_file = output_path / f"{args.device_id}-config.json"

        with open(cert_file, "w") as f:
            f.write(result["certificate_pem"])

        with open(key_file, "w") as f:
            f.write(result["private_key"])

        config = {
            "device_id": result["device_name"],
            "certificate_arn": result["certificate_arn"],
            "thing_arn": result["thing_arn"],
            "device_type": result["device_type"],
            "region": args.region,
            "certificate_file": str(cert_file),
            "private_key_file": str(key_file)
        }

        with open(config_file, "w") as f:
            json.dump(config, f, indent=2)

        logger.info(f"✓ Device provisioned successfully")
        logger.info(f"  Certificates saved to: {output_path}")
        logger.info(f"  Configuration: {config_file}")

        return 0

    except Exception as e:
        logger.error(f"✗ Provisioning failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
