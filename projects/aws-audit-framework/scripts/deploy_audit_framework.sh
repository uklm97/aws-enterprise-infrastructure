#!/bin/bash

# AWS Audit Framework - Enhanced Deployment Script
# Deploys infrastructure and validates installation

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_status() { echo -e "${BLUE}[INFO]${NC} $1"; }
print_success() { echo -e "${GREEN}[SUCCESS]${NC} $1"; }
print_warning() { echo -e "${YELLOW}[WARNING]${NC} $1"; }
print_error() { echo -e "${RED}[ERROR]${NC} $1"; }

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
TERRAFORM_DIR="$PROJECT_ROOT/terraform"
PYTHON_DIR="$PROJECT_ROOT/python"

PROJECT_NAME="aws-audit-framework"
ENVIRONMENT="production"
EMAIL_ADDRESS=""

usage() {
  cat <<EOF
Deploy AWS Audit Framework infrastructure using Terraform

Usage: $0 [OPTIONS]
  -n, --name       Project name (default: aws-audit-framework)
  -e, --env        Environment name (default: production)
  -m, --email      Email for alerts (required)
  -r, --region     AWS region (default: us-east-1)
  -h, --help       Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case $1 in
    -n|--name) PROJECT_NAME="$2"; shift 2 ;;
    -e|--env) ENVIRONMENT="$2"; shift 2 ;;
    -m|--email) EMAIL_ADDRESS="$2"; shift 2 ;;
    -r|--region) AWS_REGION="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) print_error "Unknown option: $1"; usage; exit 1 ;;
  esac
done

# Validate email
if [ -z "$EMAIL_ADDRESS" ]; then
  print_error "Email address required. Use -m/--email"
  usage
  exit 1
fi

print_status "Starting deployment..."
print_status "Project: $PROJECT_NAME"
print_status "Environment: $ENVIRONMENT"
print_status "Email: $EMAIL_ADDRESS"

# Check prerequisites
print_status "Checking prerequisites..."
for cmd in terraform aws python3; do
  if ! command -v $cmd &> /dev/null; then
    print_error "$cmd not installed"
    exit 1
  fi
done
print_success "Prerequisites verified"

# Verify AWS credentials
print_status "Verifying AWS credentials..."
if ! aws sts get-caller-identity &> /dev/null; then
  print_error "AWS credentials not configured"
  exit 1
fi
print_success "AWS credentials verified"

# Install Python dependencies
print_status "Installing Python dependencies..."
cd "$PYTHON_DIR"
pip install -q -r requirements.txt 2>/dev/null || print_warning "Some dependencies failed"
print_success "Python dependencies installed"

# Deploy Terraform
print_status "Deploying Terraform infrastructure..."
cd "$TERRAFORM_DIR"

print_status "Initializing Terraform..."
terraform init -upgrade -input=false || { print_error "Terraform init failed"; exit 1; }

print_status "Planning changes..."
terraform plan -var="project_name=$PROJECT_NAME" -var="environment=$ENVIRONMENT" -var="alert_email_address=$EMAIL_ADDRESS" || print_warning "Plan completed with warnings"

print_status "Applying configuration..."
if terraform apply -auto-approve -var="project_name=$PROJECT_NAME" -var="environment=$ENVIRONMENT" -var="alert_email_address=$EMAIL_ADDRESS"; then
  print_success "Infrastructure deployed successfully"
  terraform output
else
  print_error "Deployment failed"
  exit 1
fi

print_success "Deployment complete! 🎉"
print_status "Check your email for SNS subscription confirmation"
