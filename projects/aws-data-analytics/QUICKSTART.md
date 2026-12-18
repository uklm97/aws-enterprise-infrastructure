# AWS Data Analytics Platform - Quick Start Guide

## 5-Minute Setup

### Prerequisites
- AWS CLI configured
- Terraform >= 1.0
- Python 3.8+

### Installation

```bash
# Clone repository
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-data-analytics

# Install dependencies
pip install -r requirements.txt

# Configure your environment
cp terraform/terraform.tfvars.example terraform/terraform.tfvars
# Edit terraform/terraform.tfvars with your AWS settings
```

### Deploy Infrastructure

```bash
cd terraform
terraform init
terraform plan
terraform apply

# Back to project root
cd ..
```

### Verify Deployment

```bash
# Check AWS resources
aws s3 ls | grep data-lake
aws kinesis list-streams
aws redshift describe-clusters --query 'Clusters[*].ClusterIdentifier'
```

## Python Module Examples

### S3 Data Lake
```python
from python.data_ingestion.s3_manager import S3Manager

s3 = S3Manager()
s3.create_data_lake_bucket('my-data-lake-bucket')
s3.create_data_lake_structure('my-data-lake-bucket')
s3.set_lifecycle_policy('my-data-lake-bucket')
```

### Real-time Streaming
```python
from python.streaming.kinesis_manager import KinesisManager
import json

km = KinesisManager()
km.create_stream('my-stream', shard_count=1)

# Send data
data = {'timestamp': '2024-01-01', 'sensor_id': 'S1', 'value': 42.5}
km.put_record('my-stream', data)
```

### ETL Processing
```python
from python.etl_pipelines.glue_manager import GlueManager

gm = GlueManager()
gm.create_database('analytics_db', 'Analytics database')
gm.create_crawler('schema_crawler', 'analytics_db', 's3://my-bucket/raw/', 'arn:aws:iam::xxx:role/glue-role')
gm.start_crawler('schema_crawler')
```

### Machine Learning
```python
from python.ml.sagemaker_manager import SageMakerManager

sm = SageMakerManager()
sm.create_notebook_instance('ml-dev-notebook', 'ml.t3.medium', 'arn:aws:iam::xxx:role/sagemaker-role')
sm.start_notebook_instance('ml-dev-notebook')
```

### Analytics & Warehouse
```python
from python.analytics.redshift_manager import RedshiftManager

rm = RedshiftManager()
clusters = rm.list_clusters()

# Execute query
results = rm.execute_query(
    'my-cluster',
    'SELECT COUNT(*) as row_count FROM sales',
    password='YourPassword123'
)
print(results)
```

## Run Tests

```bash
# Run all unit tests
python -m pytest tests/ -v

# Run specific test
python -m pytest tests/test_managers.py::TestS3Manager::test_init -v
```

## Common Operations

### Upload Data to Data Lake
```bash
aws s3 cp data.csv s3://my-data-lake-bucket/raw/
```

### Monitor Kinesis Stream
```bash
aws kinesis describe-stream --stream-name my-stream
aws cloudwatch get-metric-statistics --namespace AWS/Kinesis --metric-name IncomingRecords --start-time 2024-01-01T00:00:00Z --end-time 2024-01-01T12:00:00Z --period 3600 --statistics Sum
```

### Query Redshift Cluster
```bash
aws redshift describe-clusters --cluster-identifier my-cluster
aws redshift-data execute-statement --cluster-identifier my-cluster --database analytics --secret-arn arn:aws:secretsmanager:region:account:secret:name --sql "SELECT * FROM sales LIMIT 10"
```

## Next Steps

1. **Review Architecture**: See [ARCHITECTURE.md](ARCHITECTURE.md)
2. **Detailed Guide**: See [IMPLEMENTATION_GUIDE.md](IMPLEMENTATION_GUIDE.md)
3. **Customize Configuration**: Edit terraform/terraform.tfvars
4. **Deploy Production**: Scale up resources for production workloads
5. **Configure Monitoring**: Set up CloudWatch alarms and dashboards

## Troubleshooting

### S3 Bucket Already Exists
- Bucket names must be globally unique
- Use a different bucket name or check AWS region

### Terraform State Error
- Run `terraform refresh` to update state
- Check AWS credentials with `aws sts get-caller-identity`

### Python Import Errors
- Reinstall dependencies: `pip install -r requirements.txt`
- Check Python path: `python -c "import sys; print(sys.path)"`

## Support

- **Documentation**: Check [README.md](README.md)
- **Issues**: Report in GitHub issues
- **AWS Help**: https://docs.aws.amazon.com

## License

MIT License - See LICENSE file
