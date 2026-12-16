# Troubleshooting Guide

Common issues and solutions.

## Deployment Issues

### Terraform State Lock
```bash
aws dynamodb scan --table-name terraform-state-lock
aws dynamodb delete-item --table-name terraform-state-lock \
  --key '{"LockID":{"S":"bucket/key"}}'
terraform apply
```

### S3 Access Denied
```bash
aws s3api get-bucket-policy --bucket terraform-state-bucket
aws s3api put-bucket-policy --bucket terraform-state-bucket \
  --policy file://policy.json
```

## Lambda Issues

### Timeout Error
```hcl
# Increase in terraform.tfvars
lambda_timeout = 300

terraform apply
aws logs tail /aws/lambda/function-name --follow
```

### Memory Issues
```hcl
# Increase memory
lambda_memory_size = 512

# Monitor usage
aws cloudwatch get-metric-statistics \
  --namespace AWS/Lambda --metric-name Duration
```

### Cold Start
```bash
# Use provisioned concurrency
aws lambda put-provisioned-concurrency-config \
  --function-name function-name \
  --provisioned-concurrent-executions 10
```

## DynamoDB Issues

### Throttling
```bash
# Check metrics
aws cloudwatch get-metric-statistics \
  --namespace AWS/DynamoDB \
  --metric-name ConsumedWriteCapacityUnits

# Switch to on-demand
aws dynamodb update-table --table-name users \
  --billing-mode PAY_PER_REQUEST
```

### Items Not Visible
```bash
# Check eventual consistency
aws dynamodb get-item --table-name users \
  --key '{"user_id":{"S":"123"}}' \
  --consistent-read
```

## SQS Issues

### Messages Stuck
```bash
aws sqs get-queue-attributes --queue-url <url> \
  --attribute-names All

aws sqs set-queue-attributes --queue-url <url> \
  --attributes VisibilityTimeout=600
```

## API Gateway Issues

### CORS Errors
```bash
aws apigateway put-integration-response \
  --rest-api-id api-id \
  --resource-id resource-id \
  --http-method POST \
  --status-code 200 \
  --response-parameters \
  'method.response.header.Access-Control-Allow-Origin'="'*'"
```

## SNS Issues

### Email Not Received
```bash
aws sns list-subscriptions-by-topic \
  --topic-arn arn:aws:sns:region:account:topic

# Check email for confirmation link
aws sns publish --topic-arn <arn> --message "Test"
```

## Monitoring

### No CloudWatch Metrics
```bash
aws cloudwatch put-metric-data \
  --namespace TestNamespace \
  --metric-name TestMetric \
  --value 1
```

### X-Ray Traces Missing
- Verify: enable_xray_tracing = true in terraform
- Check IAM permissions for X-Ray
- Increase sampling rate if needed

## Debugging

### View Logs
```bash
aws logs tail /aws/lambda/function-name --follow
aws logs filter-log-events --log-group-name <name> \
  --filter-pattern "ERROR"
```

### Test Locally
```bash
pytest tests/ -v -s
```

---

**See Also**: [MONITORING_GUIDE.md](MONITORING_GUIDE.md)
