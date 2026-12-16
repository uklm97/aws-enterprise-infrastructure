# Quick Start Guide

Get up and running with the AWS Cost Governance Platform in 5 minutes.

## Prerequisites

- Python 3.10 or higher
- AWS Account with appropriate credentials
- Terraform 1.0+ (optional, for infrastructure)
- pip or poetry

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd projects/aws-cost-governance
```

### 2. Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt

# For development (includes testing tools)
pip install -r requirements-dev.txt
```

### 3. Configure AWS Credentials

**Option A: Environment Variables**
```bash
export AWS_ACCESS_KEY_ID=your_key_id
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-east-1
```

**Option B: AWS CLI Configuration**
```bash
aws configure
# Follow prompts to enter credentials
```

**Option C: AWS Credentials File**
```
~/.aws/credentials
[default]
aws_access_key_id = your_key_id
aws_secret_access_key = your_secret_key
```

## Running Tests

```bash
# Run all tests
make test

# Run only unit tests
make test-unit

# Run with coverage report
make coverage
```

Expected output:
```
collected 20 items
test_budget_manager.py ✓✓✓✓
test_validators.py ✓✓✓✓✓
test_budget_integration.py ✓✓✓✓✓✓✓✓

======================== 20 passed in 2.34s ==========================
```

## Basic Usage

### Create a Budget

```python
from python.budget.budget_manager import BudgetManager

manager = BudgetManager()
manager.create_budget(
    name="monthly-budget",
    limit=10000,
    alert_threshold=80
)
```

### Monitor Costs

```python
from python.monitoring.cost_monitor import CostMonitor

monitor = CostMonitor()
costs = monitor.get_costs(
    start_date="2026-01-01",
    end_date="2026-01-31"
)
print(f"Total costs: ${costs['total']}")
```

### Get Optimization Recommendations

```python
from python.optimization.cost_optimizer import CostOptimizer

optimizer = CostOptimizer()
recommendations = optimizer.get_recommendations()
for rec in recommendations:
    print(f"Recommendation: {rec['title']}")
    print(f"Potential savings: ${rec['savings']}")
```

## Available Commands

```bash
make help              # Show all commands
make install           # Install dependencies
make test              # Run all tests  
make test-unit         # Run unit tests
make test-integration  # Run integration tests
make coverage          # Generate coverage report
make lint              # Run code linting
make format            # Auto-format code
make clean             # Clean cache/build files
```

## Deployment

### Manual Deployment

```bash
# Navigate to terraform directory
cd terraform

# Initialize terraform
terraform init

# Review changes
terraform plan

# Apply infrastructure
terraform apply
```

### Environment-Specific Deployment

```bash
# Development
terraform workspace select dev
terraform apply

# Production
terraform workspace select prod
terraform apply
```

## Configuration

Edit configuration in `python/config.py`:

```python
# Budget limits
BUDGET_MONTHLY_LIMIT = 10000
BUDGET_ALERT_THRESHOLD = 80

# Monitoring
MONITORING_INTERVAL = 3600  # seconds

# Notifications
ALERT_EMAIL = "alerts@company.com"
```

## Troubleshooting

### AWS Credentials Not Found

```bash
# Verify credentials
aws sts get-caller-identity

# If not working, check environment variables
echo $AWS_ACCESS_KEY_ID
echo $AWS_DEFAULT_REGION
```

### Tests Failing

```bash
# Check Python version (must be 3.10+)
python --version

# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Run with verbose output
pytest python/tests/ -v -s
```

### Terraform Issues

```bash
# Reinitialize terraform
cd terraform
rm -rf .terraform .terraform.lock.hcl
terraform init

# Check plan before applying
terraform plan -out=tfplan
terraform show tfplan
```

## Next Steps

1. **Review Documentation**: Check the [docs](./docs/) folder for detailed guides
2. **Explore Modules**: Review the Python modules in `python/`
3. **Customize Configuration**: Edit `python/config.py` for your needs
4. **Deploy to AWS**: Follow the [Deployment Guide](./docs/DEPLOYMENT.md)
5. **Join Community**: Contribute improvements via GitHub

## Common Use Cases

### Monthly Cost Report

```bash
# Get monthly costs
python -c "
from python.monitoring.cost_monitor import CostMonitor
monitor = CostMonitor()
costs = monitor.get_costs_monthly()
print(f'Total monthly cost: \${costs[\"total\"]}')
"
```

### Create Budget Alert

```bash
# Create budget with notifications
python -c "
from python.budget.budget_manager import BudgetManager
manager = BudgetManager()
manager.create_budget('prod', 50000, alert_email='team@company.com')
"
```

### Cleanup Unused Resources

```bash
# Identify and cleanup unused resources
python -c "
from python.automation.cost_automation import CostAutomation
auto = CostAutomation()
unused = auto.find_unused_resources()
print(f'Found {len(unused)} unused resources')
"
```

## Support & Help

- **Documentation**: See [docs](./docs/) folder
- **Issues**: Open an issue on GitHub
- **Discussions**: Use GitHub Discussions for questions
- **Email**: Contact development team

## Resources

- [AWS Cost Explorer](https://console.aws.amazon.com/cost-management/home)
- [AWS Budgets](https://console.aws.amazon.com/billing/home)
- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest)
- [Python boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)

---

**Ready to get started? Follow the steps above and run `make test` to verify your setup!**
