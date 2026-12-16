# AWS Cost Governance - Quick Start

## Setup (5 minutes)

### 1. Clone & Create Environment
```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd projects/aws-cost-governance-prod

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. Install & Test
```bash
pip install -r requirements.txt
make test
```

### 3. Configure AWS
```bash
aws configure
# or set environment variables
export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret
export AWS_REGION=us-east-1
```

### 4. Deploy
```bash
cd terraform
terraform init
terraform apply
```

## Common Commands

```bash
make test              # Run tests
make test-cov          # With coverage
make lint              # Code quality
make format            # Format code
make validate          # Validate Terraform
make deploy            # Deploy
make destroy           # Destroy
make help              # All commands
```

## Configuration

### Environment Variables
```bash
AWS_REGION=us-east-1
PROJECT_NAME=aws-cost-governance
ENVIRONMENT=prod
MONTHLY_BUDGET_LIMIT=5000
ALERT_EMAIL=admin@company.com
LOG_LEVEL=INFO
```

### Terraform
```bash
cp terraform/terraform.tfvars.example terraform/terraform.tfvars
# Edit terraform.tfvars with your values
```

## Usage

### Python
```python
from python.budget import BudgetManager

budget = BudgetManager()
budget.create_cost_budget("MyBudget", 1000.0)
status = budget.get_budget_status("MyBudget")
```

### CLI
```bash
./scripts/deploy.sh --environment prod --region us-east-1
```

## Documentation

- **README.md** - Full overview
- **DEPLOYMENT.md** - Deployment guide
- **TESTING.md** - Testing guide
- **API.md** - API reference
- **PRODUCTION_READY.md** - Checklist

## Troubleshooting

### Import Errors
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### AWS Credentials
```bash
aws configure
```

### Test Failures
```bash
pip install -r requirements-dev.txt
pytest python/tests/ -vv
```

## First Time Checklist

- [ ] Clone repository
- [ ] Create venv
- [ ] Install dependencies
- [ ] Run tests (make test)
- [ ] Configure AWS
- [ ] Edit terraform.tfvars
- [ ] Deploy (terraform apply)
- [ ] Verify resources

## Project Structure

```
aws-cost-governance-prod/
├── python/              # Code
│   ├── budget/         # Budgets
│   ├── optimization/   # Optimization
│   ├── monitoring/     # Monitoring
│   ├── automation/     # Automation
│   └── tests/          # Tests
├── terraform/          # Infrastructure
├── docs/              # Docs
└── Makefile           # Commands
```

## Next Steps

1. **Learn More**: Read README.md
2. **Deploy**: Follow docs/DEPLOYMENT.md
3. **Test**: Run make test
4. **Contribute**: See CONTRIBUTING.md

## Support

- Docs: See docs/ directory
- Issues: GitHub Issues
- Email: support@company.com

---

**Start**: `make test`  
**Deploy**: `cd terraform; terraform apply`
