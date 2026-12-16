# AWS Cost Governance Platform - Production Ready

A comprehensive, production-ready cost governance platform for AWS with advanced budget management, cost optimization, monitoring, and automation capabilities. This platform provides enterprise-grade cost control, optimization recommendations, and automated cost management workflows.

## 📋 Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Testing](#testing)
- [Deployment](#deployment)
- [Monitoring](#monitoring)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

### Core Capabilities
- **Budget Management** - Multi-level budgets with automated alerts and notifications
- **Cost Monitoring** - Real-time cost tracking with CloudWatch integration
- **Anomaly Detection** - AI-powered detection of unusual spending patterns
- **Cost Allocation** - Tag-based cost allocation and detailed reporting
- **Optimization Engine** - Automated recommendations for cost savings
- **Resource Rightsizing** - Intelligent resource optimization suggestions
- **Reserved Instances** - RI purchase and utilization recommendations
- **Savings Plans** - SP recommendations and management
- **Automated Cleanup** - Unused resource identification and cleanup
- **Cost Forecasting** - Predictive cost analysis and budgeting

### Enterprise Features
- Multi-account support
- Role-based access control (RBAC)
- Comprehensive audit logging
- Cost allocation tags
- Automated reporting and notifications
- Integration with AWS services
- Scalable architecture
- High availability setup

## 🏗️ Architecture

The system is built with modular Python components, AWS managed services, and Infrastructure as Code using Terraform for reproducible deployments.

## 📦 Project Structure

```
aws-cost-governance-prod/
├── python/              # Python core modules
├── terraform/           # Infrastructure as Code
├── scripts/            # Deployment and utility scripts
├── tests/              # Test suites
├── docs/               # Documentation
└── docker/             # Container configuration
```

## 🚀 Quick Start

### Prerequisites

- AWS Account with appropriate permissions
- AWS CLI (v2+) configured
- Terraform (>= 1.0)
- Python 3.8+

### Installation

```bash
# Clone repository
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-cost-governance-prod

# Set up Python environment
python -m venv venv
source venv/bin/activate  # or: venv\Scripts\activate on Windows
pip install -r requirements.txt

# Configure AWS
aws configure

# Deploy
./scripts/deploy.sh --environment prod --region us-east-1
```

## 📊 Usage

### Python API

```python
from aws_cost_governance.budget import BudgetManager
from aws_cost_governance.optimization import CostOptimizer

budget_mgr = BudgetManager()
optimizer = CostOptimizer()

# Create budget
budget_mgr.create_cost_budget("MonthlyCost", amount=1000.0)

# Get optimization recommendations
recommendations = optimizer.generate_optimization_report(days=30)
```

### CLI Commands

```bash
# Deploy
./scripts/deploy.sh --environment prod

# Test
make test

# Validate
./scripts/validate.sh
```

## 🧪 Testing

```bash
# Run all tests
make test

# Run with coverage
make test-coverage

# Run specific suite
make test-unit
make test-integration
```

## 📚 Documentation

See `docs/` directory for:
- ARCHITECTURE.md - System design
- DEPLOYMENT.md - Deployment guide
- CONFIGURATION.md - Configuration options
- API.md - API reference
- TROUBLESHOOTING.md - Issue resolution
- TESTING.md - Testing guide
- SECURITY.md - Security best practices

## 🆘 Troubleshooting

### Budget Alerts Not Working

```bash
aws sns list-subscriptions-by-topic --topic-arn <arn>
# Check email for SNS confirmation
```

### Cost Data Not Available

```bash
aws ce get-cost-and-usage \
  --time-period Start=2024-01-01,End=2024-01-31 \
  --granularity MONTHLY \
  --metrics BlendedCost
```

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md)

## 📄 License

MIT License - See [LICENSE](LICENSE)

## 🆘 Support

- Issues: [GitHub Issues](https://github.com/uklm97/aws-enterprise-infrastructure/issues)
- Docs: See docs/ directory
- Email: support@company.com

---

Made with ❤️ for cost-conscious AWS teams
