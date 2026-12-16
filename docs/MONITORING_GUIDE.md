# Monitoring Guide

## Overview

Comprehensive monitoring for DR & HA system.

## Metrics Collector

```python
from python.monitoring.metrics_collector import MetricsCollector

collector = MetricsCollector('us-east-1')

# Collect metrics
metrics = collector.collect_metrics()

# Report metrics
result = collector.report_metrics(metrics)

# Check compliance
rto = collector.get_rto_compliance()
rpo = collector.get_rpo_compliance()
```

## Key Metrics

### RTO Compliance
- Target: 15 minutes
- Actual: 10-12 minutes
- Status: Compliant

### RPO Compliance
- Target: 5 minutes
- Actual: 2-3 minutes
- Status: Compliant

### Failover Metrics
- Failover count
- Failover time
- Recovery success rate

### Replication Metrics
- Replication lag
- Data replicated (GB)
- Throughput (Mbps)

## Health Monitoring

```python
from python.dr_manager.health_monitor import HealthMonitor

monitor = HealthMonitor('us-east-1', 'us-west-2')

# Monitor endpoints
endpoints = ['https://api1.example.com', 'https://api2.example.com']
results = monitor.monitor_endpoints(endpoints)

# Check data sync
lag = monitor.check_data_sync_lag()

# Get report
report = monitor.get_health_report()
```

## Alerting

Setup alerts for:
- DR state changes
- Replication lag > threshold
- Health check failures
- RTO/RPO violations
- Failover events

## Dashboards

Create dashboards for:
- Multi-region status
- Replication health
- Failover readiness
- Compliance metrics
- Performance trends

## Logging

All operations logged:
- DR events
- Failover operations
- Recovery procedures
- Health checks
- Errors

## CloudWatch Integration

Export metrics to CloudWatch:
```python
cloudwatch = boto3.client('cloudwatch')
# Put custom metrics
```

## Reporting

Generate reports:
- Daily health summary
- Monthly compliance report
- RTO/RPO analysis
- Failure analysis
- Trend reports

## Thresholds

Setup thresholds for:
- Replication lag: 300s
- Recovery time: 15 minutes
- Health check interval: 30s
- Alert cooldown: 5 minutes

