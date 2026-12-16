# API Reference

## DROrchestrator

Main orchestrator for DR operations.

```python
from python.dr_manager.dr_orchestrator import DROrchestrator

dr = DROrchestrator(
    primary_region: str,
    secondary_region: str,
    tertiary_region: Optional[str] = None,
    rto_minutes: int = 15,
    rpo_minutes: int = 5
)
```

### Methods

#### assess_dr_health() -> Dict
Assess DR health status.

#### initiate_failover(force: bool = False, reason: str = "Planned failover") -> Dict
Initiate failover to secondary region.

#### initiate_recovery(target_region: str) -> Dict
Initiate recovery for a region.

#### get_dr_status() -> Dict
Get current DR status.

## FailoverManager

Manage failover operations.

```python
from python.failover_orchestration.failover_manager import FailoverManager

manager = FailoverManager(primary_region: str, secondary_region: str)
```

### Methods

#### execute_failover(strategy: str = "active-passive") -> Dict
Execute failover with specified strategy.

#### execute_fallback() -> Dict
Execute fallback to primary region.

#### get_failover_status() -> Dict
Get current failover status.

## ReplicationManager

Manage data replication.

```python
from python.data_replication.replication_manager import ReplicationManager

manager = ReplicationManager(primary_region: str, secondary_region: str)
```

### Methods

#### start_replication(resources: List[str]) -> Dict
Start replication for specified resources.

#### stop_replication() -> Dict
Stop replication.

#### check_replication_status() -> Dict
Check replication status.

#### get_replication_metrics() -> Dict
Get replication metrics.

## HealthMonitor

Monitor health status.

```python
from python.dr_manager.health_monitor import HealthMonitor

monitor = HealthMonitor(primary_region: str, secondary_region: str)
```

### Methods

#### monitor_endpoints(endpoints: list) -> Dict
Monitor health of endpoints.

#### check_data_sync_lag() -> Dict
Check data replication lag.

#### get_health_report() -> Dict
Get comprehensive health report.

## MetricsCollector

Collect DR metrics.

```python
from python.monitoring.metrics_collector import MetricsCollector

collector = MetricsCollector(region: str)
```

### Methods

#### collect_metrics() -> Dict
Collect DR metrics.

#### report_metrics(metrics: Dict) -> Dict
Report metrics.

#### get_rto_compliance() -> Dict
Check RTO compliance.

#### get_rpo_compliance() -> Dict
Check RPO compliance.

## Enums

### DRState
- HEALTHY
- DEGRADED
- PARTIAL_FAILURE
- FULL_FAILURE
- RECOVERING
- RECOVERED

### FailoverStrategy
- ACTIVE_ACTIVE
- ACTIVE_PASSIVE
- MULTI_REGION

## Error Handling

All methods raise exceptions on failure:
- `ValueError`: Invalid parameters
- `ClientError`: AWS API errors
- `Exception`: Generic errors

Exceptions include descriptive messages and are logged.

