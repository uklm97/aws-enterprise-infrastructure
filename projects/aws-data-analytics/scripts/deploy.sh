#!/bin/bash

# AWS Data Analytics Platform Deployment Script
# This script deploys the complete AWS Data Analytics Platform

set -e

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}=====================================${NC}"
echo -e "${YELLOW}AWS Data Analytics Platform Deployment${NC}"
echo -e "${YELLOW}=====================================${NC}"

# Check prerequisites
check_prerequisites() {
    echo -e "${YELLOW}Checking prerequisites...${NC}"
    
    # Check AWS CLI
    if ! command -v aws &> /dev/null; then
        echo -e "${RED}AWS CLI is not installed${NC}"
        exit 1
    fi
    
    # Check Terraform
    if ! command -v terraform &> /dev/null; then
        echo -e "${RED}Terraform is not installed${NC}"
        exit 1
    fi
    
    # Check Python
    if ! command -v python3 &> /dev/null; then
        echo -e "${RED}Python3 is not installed${NC}"
        exit 1
    fi
    
    echo -e "${GREEN}All prerequisites are met${NC}"
}

# Install Python dependencies
install_dependencies() {
    echo -e "${YELLOW}Installing Python dependencies...${NC}"
    pip install -r requirements.txt > /dev/null 2>&1
    echo -e "${GREEN}Dependencies installed${NC}"
}

# Deploy infrastructure with Terraform
deploy_terraform() {
    echo -e "${YELLOW}Deploying infrastructure with Terraform...${NC}"
    
    cd terraform
    terraform init
    terraform plan -out=tfplan
    terraform apply tfplan
    
    cd ..
    echo -e "${GREEN}Infrastructure deployment completed${NC}"
}

# Main execution
main() {
    check_prerequisites
    install_dependencies
    deploy_terraform
    
    echo -e "${GREEN}=====================================${NC}"
    echo -e "${GREEN}Deployment completed successfully!${NC}"
    echo -e "${GREEN}=====================================${NC}"
}

main "$@"
