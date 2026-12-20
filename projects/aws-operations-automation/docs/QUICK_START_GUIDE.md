# AWS Operations Automation - Quick Start Guide

## What is this?

This automation tool manages your AWS cloud resources to save money.

- Starts & Stops Servers automatically
- Creates backups automatically
- Cleans up unused resources
- Sends alerts when issues occur

## Installation (5 Steps)

1. **pip install -r requirements.txt** - Install dependencies
2. **aws configure** - Enter your AWS credentials  
3. **Edit config/automation_config.yaml** - Set your schedules
4. **Add tags to EC2 instances** - Label which servers to manage
5. **Run the automation** - Start the scheduler

## Quick Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Configure AWS
aws configure

# Test the setup
python python/cost_management/scheduled_start_stop.py

# Deploy with Terraform
cd terraform && terraform apply
```

## See Also

- Full README: README.md
- Deployment Guide: docs/DEPLOYMENT_GUIDE.md
- Architecture: docs/ARCHITECTURE.md
