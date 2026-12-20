#!/bin/bash
#
# AWS Edge IoT Platform Deployment Script
# Deploys infrastructure and initializes the platform
#

set -e

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
TERRAFORM_DIR="$PROJECT_ROOT/terraform"
PYTHON_DIR="$PROJECT_ROOT/python"
ENVIRONMENT="${1:-dev}"
AWS_REGION="${2:-us-east-1}"

echo "================================"
echo "AWS Edge IoT Platform Deployment"
echo "================================"
echo "Environment: $ENVIRONMENT"
echo "Region: $AWS_REGION"
echo "Project Root: $PROJECT_ROOT"
echo ""

# Validate prerequisites
echo "[1/5] Validating prerequisites..."
command -v aws >/dev/null 2>&1 || { echo "AWS CLI is required. Aborting."; exit 1; }
command -v terraform >/dev/null 2>&1 || { echo "Terraform is required. Aborting."; exit 1; }
command -v python3 >/dev/null 2>&1 || { echo "Python 3 is required. Aborting."; exit 1; }
echo "✓ All prerequisites met"
echo ""

# Install Python dependencies
echo "[2/5] Installing Python dependencies..."
cd "$PROJECT_ROOT"
pip install -q -r requirements.txt
echo "✓ Python dependencies installed"
echo ""

# Initialize Terraform
echo "[3/5] Initializing Terraform..."
cd "$TERRAFORM_DIR"
terraform init -upgrade
echo "✓ Terraform initialized"
echo ""

# Plan Terraform deployment
echo "[4/5] Planning Terraform deployment..."
terraform plan \
  -var="environment=$ENVIRONMENT" \
  -var="aws_region=$AWS_REGION" \
  -out="$TERRAFORM_DIR/tfplan"
echo "✓ Terraform plan created"
echo ""

# Apply Terraform deployment
echo "[5/5] Applying Terraform deployment..."
terraform apply -auto-approve "$TERRAFORM_DIR/tfplan"
echo "✓ Infrastructure deployed successfully"
echo ""

# Capture outputs
echo "Capturing Terraform outputs..."
terraform output -json > "$PROJECT_ROOT/outputs.json"
echo "✓ Outputs saved to outputs.json"
echo ""

echo "================================"
echo "Deployment Complete!"
echo "================================"
echo ""
echo "Next steps:"
echo "1. Configure device settings in config/device_config.yaml"
echo "2. Run device provisioning: python3 scripts/provision_devices.py"
echo "3. Monitor fleet: python3 scripts/monitor_fleet.py"
echo ""
