"""
Lambda@Edge Handler for IoT Edge Processing
Processes telemetry data at CloudFront edge locations
"""

import json
import base64
import logging
from datetime import datetime

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event, context):
    """
    Lambda@Edge handler for processing IoT requests at edge.

    Args:
        event: CloudFront or ALB request event
        context: Lambda context

    Returns:
        Modified request or response object
    """
    try:
        # Extract request details
        if "Records" in event:
            # CloudFront origin response event
            record = event["Records"][0]
            cf = record["cf"]
            request = cf.get("request", {})
            response = cf.get("response", {})
        else:
            # ALB or API Gateway event
            request = event
            response = {}

        # Extract device information
        headers = request.get("headers", {})
        device_id = get_header_value(headers, "x-device-id", "unknown")

        # Process the request
        logger.info(f"Edge Processing: Device={device_id}")

        # Add custom headers to response
        if "headers" not in response:
            response["headers"] = {}

        response["headers"]["x-edge-processed"] = [{
            "key": "X-Edge-Processed",
            "value": "true"
        }]

        response["headers"]["x-process-timestamp"] = [{
            "key": "X-Process-Timestamp",
            "value": datetime.utcnow().isoformat()
        }]

        return request if "Records" in event else response

    except Exception as e:
        logger.error(f"Error in edge processing: {str(e)}")
        return request if "Records" in event else {
            "statusCode": 500,
            "body": json.dumps({"error": "Edge processing failed"})
        }


def get_header_value(headers, key, default=None):
    """Extract header value from CloudFront headers object."""
    for header_name, header_values in headers.items():
        if header_name.lower() == key.lower():
            if isinstance(header_values, list) and len(header_values) > 0:
                return header_values[0].get("value", default)
            return header_values
    return default
