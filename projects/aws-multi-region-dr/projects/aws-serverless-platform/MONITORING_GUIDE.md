# Monitoring & Observability Guide

Setup comprehensive monitoring for the serverless platform.

## CloudWatch Dashboards

### Create Main Dashboard

```bash
aws cloudwatch put-dashboard \
  --dashboard-name ServerlessPlatform \
  --dashboard-body file://dashboards/main.json
```

### Key Metrics to Monitor

**Lambda:**
- Invocations (count)
- Errors (count)
- Duration (average, max, p99)
- Throttles (count)
- Concurrent Executions

**DynamoDB:**
- ConsumedReadCapacityUnits
- ConsumedWriteCapacityUnits
- ThrottledRequests
- ItemCount
- Latency (p50, p99)

**SQS:**
- ApproximateNumberOfMessages
- NumberOfMessagesSent
- NumberOfMessagesReceived
- ApproximateAgeOfOldestMessage

**SNS:**
- NumberOfMessagesPublished
- NumberOfNotificationsDelivered
- NumberOfNotificationsFailed

**API Gateway:**
- Count (requests)
- Latency (average, p99)
- 4XXError
- 5XXError

## CloudWatch Alarms

### Create Alarms

```bash
# Lambda Errors
aws cloudwatch put-metric-alarm \
  --alarm-name lambda-errors-high \
  --metric-name Errors \
  --namespace AWS/Lambda \
  --statistic Sum \
  --period 300 \
  --threshold 5 \
  --comparison-operator GreaterThanThreshold \
  --alarm-actions arn:aws:sns:region:account:topic

# DynamoDB Throttles
aws cloudwatch put-metric-alarm \
  --alarm-name dynamodb-throttles \
  --metric-name ThrottledRequests \
  --namespace AWS/DynamoDB \
  --statistic Sum \
  --period 300 \
  --threshold 10 \
  --comparison-operator GreaterThanThreshold
```

### Recommended Thresholds

| Metric | Threshold | Action |
|--------|-----------|--------|
| Lambda Errors | > 5 | Investigate logs |
| Lambda Duration p99 | > 10s | Optimize code |
| DynamoDB Throttles | > 10 | Increase capacity |
| API Latency p99 | > 1000ms | Check Lambda |
| SQS Age | > 300s | Increase concurrency |

## X-Ray Tracing

### Enable X-Ray

```hcl
# terraform/terraform.tfvars
enable_xray_tracing = true
xray_sampling_rate = 0.1  # 10% sampling
```

### View Traces

```bash
# Get service map
aws xray get-service-graph \
  --start-time 2024-01-01T00:00:00Z \
  --end-time 2024-01-02T00:00:00Z

# View trace details
aws xray get-trace-summaries \
  --start-time 2024-01-01T00:00:00Z \
  --end-time 2024-01-02T00:00:00Z
```

## Logs Insights Queries

### Find High-Duration Executions

```
fields @duration, @message, @functionName
| filter @duration > 5000
| sort @duration desc
| stats max(@duration), avg(@duration) by @functionName
```

### Error Analysis

```
fields @timestamp, @message, @logStream
| filter @message like /ERROR/
| stats count() as errorCount by @logStream
| sort errorCount desc
```

### Performance Analysis

```
fields @duration, @maxMemoryUsed, @memorySize
| stats avg(@duration), avg(@maxMemoryUsed/1024/1024) by bin(5m)
```

## Custom Metrics

### Publish Custom Metric

```python
import boto3
import json

cloudwatch = boto3.client('cloudwatch')

cloudwatch.put_metric_data(
    Namespace='ServerlessPlatform',
    MetricData=[
        {
            'MetricName': 'OrdersProcessed',
            'Value': 10,
            'Unit': 'Count',
            'Timestamp': datetime.utcnow(),
            'Dimensions': [
                {'Name': 'Service', 'Value': 'OrderProcessor'},
                {'Name': 'Environment', 'Value': 'prod'}
            ]
        }
    ]
)
```

## Alerts & Notifications

### Configure SNS Notifications

```bash
# Subscribe to alerts
aws sns subscribe \
  --topic-arn arn:aws:sns:region:account:alerts \
  --protocol email \
  --notification-endpoint ops@company.com
```

### On-Call Setup

Integrate with PagerDuty or Opsgenie:

```bash
# SNS → PagerDuty
aws sns subscribe \
  --topic-arn arn:aws:sns:region:account:alerts \
  --protocol https \
  --notification-endpoint https://pagerduty-integration-url
```

## Health Checks

### Endpoint Health Check

```bash
curl -s https://api/health | jq .

# Output:
{
  "status": "healthy",
  "timestamp": 1672531200,
  "services": {
    "lambda": "ok",
    "dynamodb": "ok",
    "sqs": "ok"
  }
}
```

### Synthetic Monitoring

```bash
# Monitor API endpoint every 5 minutes
aws synthetics create-canary \
  --name serverless-platform-canary \
  --code "Handler=index.handler, Script=script.js" \
  --execution-role-arn arn:aws:iam::account:role/canary-role \
  --schedule "rate(5 minutes)"
```

## Cost Monitoring

### Set Budget Alerts

```bash
aws budgets create-budget \
  --account-id 123456789012 \
  --budget '{"BudgetName":"Serverless","BudgetLimit":{"Amount":"1000","Unit":"USD"}}'
```

### Cost Analysis

```bash
# View daily costs
aws ce get-cost-and-usage \
  --time-period Start=2024-01-01,End=2024-01-31 \
  --granularity DAILY \
  --metrics BlendedCost \
  --group-by Type=DIMENSION,Key=SERVICE
```

## Dashboards

### View CloudWatch Dashboard

```bash
aws cloudwatch get-dashboard --dashboard-name ServerlessPlatform
```

### Useful Queries

```bash
# Lambda invocations over time
aws cloudwatch get-metric-statistics \
  --namespace AWS/Lambda \
  --metric-name Invocations \
  --start-time 2024-01-01T00:00:00Z \
  --end-time 2024-01-02T00:00:00Z \
  --period 3600 \
  --statistics Sum

# DynamoDB consumed capacity
aws cloudwatch get-metric-statistics \
  --namespace AWS/DynamoDB \
  --metric-name ConsumedWriteCapacityUnits \
  --start-time 2024-01-01T00:00:00Z \
  --end-time 2024-01-02T00:00:00Z \
  --period 3600 \
  --statistics Sum
```

---

**See Also**: [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
