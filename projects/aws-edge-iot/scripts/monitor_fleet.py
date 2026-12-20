#!/usr/bin/env python3
"""
Fleet Monitoring Script
Monitors IoT device fleet status and health
"""

import sys
import json
import time
import argparse
import logging
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from python.fleet_manager import FleetManager

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def print_fleet_status(status):
    """Pretty print fleet status."""
    print("\n" + "=" * 50)
    print("IoT Fleet Status")
    print("=" * 50)
    print(f"Total Devices: {status['total_devices']}")
    print(f"Timestamp: {status['timestamp']}")
    print("-" * 50)
    
    if status['devices']:
        print("\nDevices:")
        for device in status['devices'][:10]:  # Show first 10
            print(f"  - {device['thingName']}")
    
    if len(status['devices']) > 10:
        print(f"  ... and {len(status['devices']) - 10} more")
    
    print("=" * 50 + "\n")


def main():
    """Main monitoring function."""
    parser = argparse.ArgumentParser(
        description="Monitor IoT fleet status"
    )
    parser.add_argument(
        "--region",
        default="us-east-1",
        help="AWS region"
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=30,
        help="Monitoring interval in seconds"
    )
    parser.add_argument(
        "--output",
        help="Save status to JSON file"
    )

    args = parser.parse_args()

    try:
        fleet_manager = FleetManager(region_name=args.region)

        logger.info("Starting fleet monitoring...")
        logger.info(f"Monitoring interval: {args.interval}s")

        iteration = 0
        while True:
            try:
                status = fleet_manager.get_fleet_status()
                print_fleet_status(status)

                # Save to file if specified
                if args.output:
                    with open(args.output, "w") as f:
                        json.dump(status, f, indent=2)

                # Publish metrics
                fleet_manager.publish_fleet_metric(
                    "DeviceCount",
                    status['total_devices']
                )

                iteration += 1
                logger.info(f"Status update #{iteration} complete")

                time.sleep(args.interval)

            except KeyboardInterrupt:
                print("\n\nMonitoring stopped by user")
                break
            except Exception as e:
                logger.error(f"Error during monitoring: {e}")
                time.sleep(args.interval)

        return 0

    except Exception as e:
        logger.error(f"✗ Monitoring failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
