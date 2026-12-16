# AWS Cost Governance - API Reference

## BudgetManager API

### Overview
Manages AWS budgets, cost tracking, and budget alerts.

### Methods

#### `create_cost_budget(budget_name, amount, time_unit="MONTHLY")`

Create a cost budget with notifications.

**Parameters:**
- `budget_name` (str): Name of the budget
- `amount` (float): Budget limit in USD
- `time_unit` (str): MONTHLY, QUARTERLY, or ANNUALLY

**Returns:** bool - True if successful

**Example:**
```python
from python.budget import BudgetManager

manager = BudgetManager(region="us-east-1")
manager.create_cost_budget(
    budget_name="Production",
    amount=5000.0,
    time_unit="MONTHLY"
)
```

#### `get_budget_status(budget_name: str) -> dict`

Get current budget status and spending.

**Returns:** Dictionary with name, limit, spent, time_unit

**Example:**
```python
status = manager.get_budget_status("Production")
print(f"Spent: ${status['spent']} of ${status['limit']}")
```

#### `get_cost_by_service(start_date, end_date) -> DataFrame`

Get cost breakdown by service.

**Example:**
```python
costs = manager.get_cost_by_service("2024-01-01", "2024-01-31")
print(costs.groupby('Service')['Cost'].sum())
```

## CostOptimizer API

### Overview
Provides cost optimization analysis and recommendations.

### Methods

#### `generate_optimization_report(days=30) -> dict`

Generate comprehensive optimization report.

**Example:**
```python
from python.optimization import CostOptimizer

optimizer = CostOptimizer()
report = optimizer.generate_optimization_report(days=30)
```

## CostMonitor API

### Overview
Monitors costs and generates alerts.

### Methods

#### `get_cost_summary(days=30) -> dict`

Get comprehensive cost summary.

**Example:**
```python
from python.monitoring import CostMonitor

monitor = CostMonitor()
summary = monitor.get_cost_summary(days=30)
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

## Exception Handling

```python
from python.exceptions import (
    BudgetError, ValidationError, AWSAPIError
)

try:
    manager.create_cost_budget("test", 1000)
except ValidationError as e:
    print(f"Validation error: {e.message}")
except BudgetError as e:
    print(f"Budget error: {e.message}")
```

## Logging

```python
from python.logger import setup_logger

logger = setup_logger(
    name="my_app",
    level="DEBUG",
    log_file="cost_governance.log"
)

logger.info("Application started")
```

## Best Practices

1. Use configuration management for settings
2. Handle exceptions appropriately
3. Validate input before API calls
4. Log important operations
5. Use retry logic for resilience
6. Monitor performance metrics
