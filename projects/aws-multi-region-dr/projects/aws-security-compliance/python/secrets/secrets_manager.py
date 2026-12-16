"""AWS Secrets Manager - Secret rotation and access management"""
import boto3
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


class SecretsManager:
    """AWS Secrets Manager for secret management and rotation."""

    def __init__(self, region_name: str = "us-east-1") -> None:
        self.region_name = region_name
        self.secrets_client = boto3.client("secretsmanager", region_name=region_name)
        logger.info(f"Initialized SecretsManager")

    def create_secret(self, name: str, secret_value: str,
                     description: Optional[str] = None) -> bool:
        """Create a new secret."""
        try:
            self.secrets_client.create_secret(
                Name=name,
                SecretString=secret_value,
                Description=description or f"Secret: {name}")
            logger.info(f"Secret {name} created")
            return True
        except Exception as e:
            logger.error(f"Error creating secret: {str(e)}")
            return False

    def get_secret(self, name: str) -> Optional[str]:
        """Get secret value."""
        try:
            response = self.secrets_client.get_secret_value(SecretId=name)
            return response.get("SecretString") or response.get("SecretBinary")
        except Exception as e:
            logger.error(f"Error getting secret: {str(e)}")
            return None

    def rotate_secret(self, name: str, rotation_days: int = 30) -> bool:
        """Enable automatic secret rotation."""
        try:
            self.secrets_client.rotate_secret(
                SecretId=name,
                RotationRules={"AutomaticallyAfterDays": rotation_days})
            logger.info(f"Rotation enabled for {name}")
            return True
        except Exception as e:
            logger.error(f"Error rotating secret: {str(e)}")
            return False

    def delete_secret(self, name: str, force_delete: bool = False) -> bool:
        """Delete a secret."""
        try:
            self.secrets_client.delete_secret(
                SecretId=name,
                ForceDeleteWithoutRecovery=force_delete)
            logger.info(f"Secret {name} deleted")
            return True
        except Exception as e:
            logger.error(f"Error deleting secret: {str(e)}")
            return False

    def list_secrets(self) -> list:
        """List all secrets."""
        try:
            response = self.secrets_client.list_secrets()
            return response.get("SecretList", [])
        except Exception as e:
            logger.error(f"Error listing secrets: {str(e)}")
            return []

    def get_secret_metadata(self, name: str) -> Dict[str, Any]:
        """Get secret metadata."""
        try:
            response = self.secrets_client.describe_secret(SecretId=name)
            return {
                "name": response.get("Name"),
                "description": response.get("Description"),
                "created_date": str(response.get("CreatedDate")),
                "region": self.region_name
            }
        except Exception as e:
            logger.error(f"Error getting metadata: {str(e)}")
            return {}
