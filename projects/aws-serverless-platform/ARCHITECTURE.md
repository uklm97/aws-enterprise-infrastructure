# AWS Serverless Platform Architecture

Production-ready serverless platform design on AWS.

## System Overview

```
Client → API Gateway → Lambda Functions ↔ DynamoDB
                            ↓
                    Step Functions → SQS/SNS
                            ↓
                    CloudWatch/X-Ray
```

## Core Components

### API Gateway
- REST API endpoints with authentication
- Rate limiting (1000 rps sustained, 2000 burst)
- CORS support
- Regional deployment

### Lambda Functions
- **Order Processor**: Validates and stores orders
- **Notification Sender**: Sends notifications via SNS
- Runtime: Python 3.9
- Memory: 256-512 MB
- Timeout: 30-300 seconds
- Auto-scaling with unlimited concurrency

### DynamoDB Tables
- **Users**: Partition Key=user_id, Sort Key=email
  - GSI: email-index, created-at-index
  - Stream: NEW_AND_OLD_IMAGES
  - Encryption: KMS, PITR enabled
  
- **Orders**: Partition Key=order_id, Sort Key=user_id
  - GSI: user-orders-index, status-index
  - Stream: NEW_AND_OLD_IMAGES
  - Encryption: KMS, PITR enabled

### SQS Queues
- **Main Queue**: order-processing (Visibility: 300s, Retention: 14 days)
- **Dead Letter Queue**: order-processing-dlq (Max Receives: 3)
- Encryption: KMS
- Long Polling enabled

### SNS Topics
- **order-notifications**: Customer notifications
- **system-alerts**: Operational alerts
- Encryption: KMS
- Email subscriptions enabled

### Step Functions
- **Order Workflow**: ProcessOrder → SendNotification
- Retry Policy: Max 6 attempts, 2s intervals
- Error Handling: Catch all errors
- Logging: CloudWatch logs enabled

### Monitoring
- **CloudWatch**: Metrics, logs, alarms
- **X-Ray**: Distributed tracing, 10% sampling
- **Alarms**: Lambda errors, DynamoDB throttles

## Security Architecture

### Encryption
- **At Rest**: KMS with customer-managed keys
- **In Transit**: TLS 1.2+
- **Keys**: Automatic rotation enabled

### Access Control
- **API Keys**: Optional authentication
- **IAM Roles**: Least privilege policies
- **VPC Support**: Security groups for Lambda (optional)

### Audit & Logging
- CloudTrail for API calls
- CloudWatch Logs (14 day retention)
- X-Ray tracing enabled

## Scalability & Performance

### Auto-Scaling
- Lambda: Unlimited concurrent executions
- DynamoDB: On-demand billing (auto-scales)
- API Gateway: Auto-scales to 10K+ rps

### Latency Characteristics
- Lambda: 1-100ms cold start, <1ms warm
- DynamoDB: <10ms for single items
- API Gateway: <100ms latency

### Throughput
- SQS: 1000s messages/second
- SNS: 100,000s messages/second
- DynamoDB: Scales to table limits

## Data Flow

**Order Processing:**
1. API POST /orders → API Gateway
2. Validate & authenticate → Lambda
3. Store in DynamoDB & queue in SQS
4. Step Functions orchestrates workflow
5. SNS publishes notifications
6. CloudWatch logs & X-Ray traces

## Cost Optimization

### Pricing (On-Demand)
- Lambda: $0.20/M invocations
- DynamoDB: $1.25/M writes, $0.25/M reads
- SQS: $0.40/M requests
- SNS: $0.50/M notifications
- API Gateway: $3.50/M requests

### Monthly Estimates
- Dev: $5-10
- Staging: $20-50
- Production: $100-500+

## Disaster Recovery

### Backup Strategy
- DynamoDB: Point-in-time recovery
- SQS: 14-day message retention
- Configuration: Git + Terraform
- Logs: 14-30 day retention

### RTO/RPO
- RTO: <5 minutes
- RPO: <1 minute

---

**See Also**: [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md), [SECURITY_GUIDE.md](SECURITY_GUIDE.md)
