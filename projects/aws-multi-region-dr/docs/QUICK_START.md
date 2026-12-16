# Quick Start Guide

Get started with AWS Multi-Region DR & HA in 5 minutes.

## Prerequisites

- Python 3.8+
- pip

## Installation

```bash
# Navigate to project
cd aws-multi-region-dr

# Install dependencies
pip install -r requirements.txt
```

## Run Your First DR Operation

```python
from python.dr_manager.dr_orchestrator import DROrchestrator

# Initialize DR orchestrator
dr = DROrchestrator(
    primary_region="us-east-1",
    secondary_region="us-west-2",
    rto_minutes=15,
    rpo_minutes=5
)

# Check DR health
health = dr.assess_dr_health()
print(f"DR State: {health['dr_state']}")

# Get DR status
status = dr.get_dr_status()
print(f"Status: {status}")

# Initiate failover (when needed)
failover_result = dr.initiate_failover(reason="Emergency failover")
print(f"Failover Status: {failover_result['status']}")

# Initiate recovery
recovery_result = dr.initiate_recovery("us-east-1")
print(f"Recovery Status: {recovery_result['status']}")
```

## Run Tests

```bash
# Run all tests
pytest -v

# Run with coverage
pytest --cov=python --cov-report=term-missing

# Run specific test file
pytest tests/test_dr_orchestrator.py -v
```

## Next Steps

1. Review [ARCHITECTURE.md](ARCHITECTURE.md) for system design
2. Check [LOCAL_TESTING_GUIDE.md](LOCAL_TESTING_GUIDE.md) for testing
3. Read [FAILOVER_PROCEDURES.md](FAILOVER_PROCEDURES.md) for failover
4. Explore [API_REFERENCE.md](API_REFERENCE.md) for all modules

## Troubleshooting

If tests fail, ensure:
- Python 3.8+ is installed
- Dependencies are installed: `pip install -r requirements.txt`
- moto is properly installed for AWS mocking

## Support

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common issues.

